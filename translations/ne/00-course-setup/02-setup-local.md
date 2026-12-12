# स्थानीय सेटअप 🖥️

**यदि तपाईं सबै कुरा आफ्नै ल्यापटपमा चलाउन चाहनुहुन्छ भने यो मार्गदर्शिका प्रयोग गर्नुहोस्.**   
तपाईंसँग दुई विकल्प छन्: **(A) नेटिभ Python + भर्चुअल वातावरण** वा **(B) Docker सहितको VS Code Dev Container**.  
तपाईंलाई जुन सजिलो लाग्छ त्यही रोज्नुहोस्—दुवैबाट उही पाठहरूमा पुगिन्छ।

## १. पूर्वापेक्षाहरू

| उपकरण               | संस्करण / टिप्पणीहरू                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) सिफारिस गरिएको; Python 3.12 न्यूनतम |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) पाठ ६–९ र ११ का TypeScript नमुनाहरूका लागि |
| **Git**            | नवीनतम (Xcode सँग आउँछ / Windows का लागि Git / Linux प्याकेज व्यवस्थापक)                   |
| **VS Code**        | वैकल्पिक तर सिफारिस गरिएको <https://code.visualstudio.com>                             |
| **Docker Desktop** | *केवल* विकल्प B का लागि। निःशुल्क स्थापना: <https://docs.docker.com/desktop/>                |

> 💡 **सुझाव** – टर्मिनलमा उपकरणहरू जाँच गर्नुहोस्:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript नमुनाहरूका लागि, निर्भरताहरू स्थापना गर्नुअघि `node --version` जाँच गर्नुहोस्। प्रत्येक नमुना डाइरेक्टरीमा गएर चलाउनुहोस् `npm ci`, `npm run build`, र `npm start`। समावेश गरिएको TypeScript 5 कम्पाइलर नै प्रयोग गर्नुहोस्: नमुनाहरूमा `ts-node`चाहिन्छ, जुन कम्पाइलर API TypeScript 7 मा उपलब्ध छैन।

Python 3.14 ले Python परियोजनाबाट बग समाधान र सुरक्षा अद्यावधिकहरू पाउँछ। Python
3.12 र 3.13 ले सुरक्षा अद्यावधिकहरू पाउन जारी राख्छन्, तर नयाँ वातावरणका लागि
सिफारिस गरिएको सुरुवाती विकल्प होइनन्। [Python संस्करणको स्थिति](https://devguide.python.org/versions/)
इन्टरप्रेटर छनोट गर्दा हेर्नुहोस्।

नयाँ Python संस्करणमा हरेक पाठका प्याकेजहरू उपलब्ध छन् भन्ने नठानी
सिफारिस गरिएको संस्करणबाट सुरु गर्नुहोस्। विशेष गरी, पाठ २० मा प्रयोग हुने FAISS लाइब्रेरीलाई तपाईंको Python संस्करण र अपरेटिङ सिस्टमका लागि
बनाइएको संस्करण चाहिन्छ।

## २. विकल्प A – नेटिभ Python (सबैभन्दा छिटो)

### चरण १ यो रिपो क्लोन गर्नुहोस्

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### चरण २ भर्चुअल वातावरण बनाउनुहोस् र सक्रिय गर्नुहोस्

पहिले चलाउनुहोस् `python --version` तपाईंको टर्मिनलले कुन इन्टरप्रेटर प्रयोग गरिरहेको छ भनेर जाँच गर्न।
यदि तपाईं पहिलेको वातावरण अपग्रेड गर्दै हुनुहुन्छ भने, पुरानो वातावरण प्रतिलिपि गर्नुको सट्टा
नयाँ Python स्थापनासहित नयाँ वातावरण बनाउनुहोस्। भर्चुअल वातावरणले
यस पाठ्यक्रमका प्याकेजहरूलाई अन्य परियोजनाहरूबाट अलग राख्छ।

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ प्रम्प्ट अब यसबाट सुरु हुनुपर्छ (.venv)—यसको अर्थ तपाईं वातावरणभित्र हुनुहुन्छ।

### चरण ३ निर्भरताहरू स्थापना गर्नुहोस्

```bash
python -m pip install -r requirements.txt
python -m pip check
```

यदि कुनै पाठको आफ्नै `requirements.txt`छ भने, त्यस पाठका लागि छुट्टै भर्चुअल वातावरण बनाएर
त्यही फाइल स्थापना गर्नुहोस्। यसले त्यसका SDK संस्करणहरूलाई एकै ठाउँमा राख्छ;
उदाहरणका लागि, पाठ १७ ले छुट्टै पिन गरिएको Agent Framework स्ट्याक प्रयोग गर्छ।

यस खण्डमा जानुहोस्: [API कुञ्जीहरू](#3-add-your-api-keys)

## २. विकल्प B – VS Code Dev Container (Docker)

हामीले यो रिपो र पाठ्यक्रम [डेभलपमेन्ट कन्टेनर](https://containers.dev?WT.mc_id=academic-105485-koreyst) सहित सेटअप गरेका छौँ, जसले Universal इमेजका .NET, Node.js र Java उपकरणहरू राख्छ र Python 3.14.11 चयन गर्छ। कन्फिगरेसन यहाँ छ `.devcontainer/devcontainer.json`। नोटबुक खोल्दा, चयन गर्नुहोस् **Python (GenAI पाठ्यक्रम)** कर्नेल।

>**यो किन रोज्ने?**
>Codespaces सँग उस्तै वातावरण; निर्भरताहरूमा कुनै फरक पर्दैन।

### चरण ० अतिरिक्त उपकरणहरू स्थापना गर्नुहोस्

Docker Desktop — ```docker --version``` काम गरिरहेको छ भनी पक्का गर्नुहोस्।
VS Code Remote – Containers एक्स्टेन्सन (ID: ms-vscode-remote.remote-containers).

### चरण १ VS Code मा रिपो खोल्नुहोस्

File ▸ Open Folder… → generative-ai-for-beginners

VS Code ले .devcontainer पत्ता लगाउँछ/ र एउटा प्रम्प्ट देखाउँछ।

### चरण २ कन्टेनरमा फेरि खोल्नुहोस्

“Reopen in Container” मा क्लिक गर्नुहोस्। Python र पाठ्यक्रमका प्याकेजहरू स्थापना हुँदा पहिलो बिल्डमा केही मिनेट लाग्न सक्छ।
टर्मिनल प्रम्प्ट देखिएपछि, तपाईं कन्टेनरभित्र हुनुहुन्छ।

## २. विकल्प C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) स्थापना गर्नका लागि हलुका इन्स्टलर [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)र Python लगायत केही प्याकेजहरू
स्थापना गर्न हो। Conda आफैँ एउटा प्याकेज व्यवस्थापक हो, जसले विभिन्न Python भर्चुअल वातावरणहरू [**र प्याकेजहरू**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) बीच सेटअप गर्न र स्विच गर्न सजिलो बनाउँछ। यसले उपलब्ध नभएका प्याकेजहरू स्थापना गर्न पनि मद्दत गर्छ `pip`.

### चरण ० Miniconda स्थापना गर्नुहोस्

पालना गर्नुहोस् [MiniConda स्थापना मार्गदर्शिका](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) यसलाई सेटअप गर्न।

```bash
conda --version
```

### चरण १ भर्चुअल वातावरण बनाउनुहोस्

दिइएको `.devcontainer/environment.yml` फाइल रिपोको मूल डाइरेक्टरीबाट प्रयोग गर्नुहोस्।

### चरण २ आफ्नो वातावरण फाइल भर्नुहोस्

यो फाइलले Conda को `defaults`
च्यानलमा उपलब्ध नवीनतम Python 3.14 प्याच संस्करण चयन गर्छ। Conda प्याकेजहरू Python.org को संस्करणभन्दा पछि उपलब्ध हुन सक्छन्; तुरुन्तै ठ्याक्कै Python 3.14.11 इन्टरप्रेटर चाहिन्छ भने विकल्प A प्रयोग गर्नुहोस्।
तुरुन्तै ठ्याक्कै Python 3.14.11 इन्टरप्रेटर चाहिन्छ भने विकल्प A प्रयोग गर्नुहोस्।

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### चरण ३ आफ्नो Conda वातावरण बनाउनुहोस्

तलका आदेशहरू आफ्नो/टर्मिनल

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

मा चलाउनुहोस्। कुनै समस्या आएमा [Conda वातावरणसम्बन्धी मार्गदर्शिका](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) हेर्नुहोस्।

## २ विकल्प D – क्लासिक Jupyter / Jupyter Lab (तपाईंको ब्राउजरमा)

> **यो कसका लागि हो?**  
> क्लासिक Jupyter इन्टरफेस मन पराउने वा VS Code बिना नोटबुकहरू चलाउन चाहने जोकोहीका लागि।  

### चरण १ Jupyter स्थापना भएको सुनिश्चित गर्नुहोस्

Jupyter स्थानीय रूपमा सुरु गर्न, टर्मिनलमा जानुहोस्/कमाण्ड लाइनमा, पाठ्यक्रमको डाइरेक्टरीमा जानुहोस् र यो चलाउनुहोस्:

```bash
jupyter notebook
```

वा

```bash
jupyterhub
```

यसले Jupyter इन्स्ट्यान्स सुरु गर्नेछ र त्यसमा पहुँच गर्ने URL कमाण्ड लाइन विन्डोमा देखाउनेछ।

URL मा पहुँच गरेपछि, तपाईंले पाठ्यक्रमको रूपरेखा देख्न र कुनै पनि `*.ipynb` फाइलमा जान सक्नुहुनेछ। उदाहरणका लागि, `08-building-search-applications/python/oai-solution.ipynb`.

## ३. आफ्नो API कुञ्जीहरू थप्नुहोस्

कुनै पनि प्रकारको एप्लिकेसन बनाउँदा API कुञ्जीहरू सुरक्षित राख्नु महत्त्वपूर्ण हुन्छ। कुनै पनि API कुञ्जी सिधै आफ्नो कोडमा नराख्न हामी सिफारिस गर्छौँ। ती विवरणहरू सार्वजनिक रिपोमा कमिट गर्दा सुरक्षा समस्या आउन सक्छ र खराब व्यक्तिले प्रयोग गरेमा अनपेक्षित खर्चसमेत हुन सक्छ।
यहाँ कसरी बनाउने भन्ने चरणबद्ध मार्गदर्शिका छ `.env` Python का लागि फाइल र Microsoft Foundry Models का प्रमाण-पत्रहरू थप्ने:

> **टिप्पणी:** यस मार्गदर्शिकामा प्रयोग गरिएको छ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [पाठ १७](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ले उही न्यूनतम Python संस्करण र मोडेल API कुञ्जीको सट्टा Microsoft Entra ID प्रमाणीकरण प्रयोग गर्छ; त्यस पाठको स्थानीय सेटअप पालना गर्नुहोस्। पूर्ण रूपमा अफलाइन काम गर्न चाहनुहुन्छ? हेर्नुहोस् [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **आफ्नो परियोजना डाइरेक्टरीमा जानुहोस्**: टर्मिनल वा कमाण्ड प्रम्प्ट खोल्नुहोस् र फाइल बनाउन चाहेको आफ्नो परियोजनाको मूल डाइरेक्टरीमा जानुहोस् `.env` फाइल।

   ```bash
   cd path/to/your/project
   ```

2. **बनाउनुहोस् `.env` फाइल**: फाइल नामको नयाँ फाइल बनाउन आफ्नो रोजाइको टेक्स्ट एडिटर प्रयोग गर्नुहोस् `.env`। कमाण्ड लाइन प्रयोग गर्दै हुनुहुन्छ भने, तपाईं प्रयोग गर्न सक्नुहुन्छ `touch` (Unix-आधारित प्रणालीहरूमा) वा `echo` (Windows मा):

   Unix-आधारित प्रणालीहरू:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **सम्पादन गर्नुहोस् `.env` फाइल**: खोल्नुहोस् `.env` फाइल टेक्स्ट एडिटरमा (जस्तै, VS Code, Notepad++ वा अन्य कुनै एडिटर)। फाइलमा तलका लाइनहरू थप्नुहोस् र खाली ठाउँहरूमा आफ्नो Microsoft Foundry परियोजनाको वास्तविक एन्डपोइन्ट र API कुञ्जी राख्नुहोस्:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फाइल सुरक्षित गर्नुहोस्**: परिवर्तनहरू सुरक्षित गरेर टेक्स्ट एडिटर बन्द गर्नुहोस्।

5. **स्थापना गर्नुहोस् `python-dotenv`**: यदि अहिलेसम्म गर्नुभएको छैन भने, तपाईंले `python-dotenv` फाइलबाट वातावरणीय चरहरू आफ्नो Python एप्लिकेसनमा लोड गर्न प्याकेज स्थापना गर्नुपर्नेछ। तपाईं यसलाई `.env` प्रयोग गरेर स्थापना गर्न सक्नुहुन्छ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **आफ्नो Python स्क्रिप्टमा वातावरणीय चरहरू लोड गर्नुहोस्**: आफ्नो Python स्क्रिप्टमा, `python-dotenv` फाइलबाट वातावरणीय चरहरू लोड गर्न प्याकेज प्रयोग गर्नुहोस् `.env` :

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

यति नै हो! तपाईंले सफलतापूर्वक एउटा `.env` फाइल बनाउनुभयो, Microsoft Foundry Models का प्रमाण-पत्रहरू थप्नुभयो र तिनलाई आफ्नो Python एप्लिकेसनमा लोड गर्नुभयो।

🔐 .env कहिल्यै कमिट नगर्नुहोस्—यो पहिले नै .gitignore मा छ।
सबै प्रदायकका निर्देशनहरू यहाँ छन् [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## ४. अब के गर्ने?

| म चाहन्छु…          | यहाँ जानुहोस्…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| पाठ १ सुरु गर्नुहोस्      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM प्रदायक सेटअप गर्नुहोस् | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| अन्य शिक्षार्थीहरूलाई भेट्नुहोस् | [हाम्रो Discord मा सहभागी हुनुहोस्](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ५. समस्या समाधान

| लक्षण                                   | समाधान                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python लाई PATH मा थप्नुहोस् वा स्थापना गरेपछि टर्मिनल फेरि खोल्नुहोस्            |
| `pip` wheels बिल्ड गर्न सकिँदैन (Windows)       | `pip install --upgrade pip setuptools wheel` त्यसपछि पुनः प्रयास गर्नुहोस्।        |
| `ModuleNotFoundError: dotenv`             | चलाउनुहोस् `pip install -r requirements.txt` (वातावरण स्थापना गरिएको थिएन).   |
| Docker बिल्ड असफल हुन्छ *डिस्कमा ठाउँ छैन*        | Docker Desktop ▸ *सेटिङहरू* ▸ *स्रोतहरू* → डिस्कको आकार बढाउनुहोस्। |
| VS Code ले फेरि खोल्न बारम्बार अनुरोध गर्छ         | तपाईंसँग दुवै विकल्प सक्रिय हुन सक्छन्; एउटामात्र छान्नुहोस् (venv **वा** कन्टेनर)|
| OpenAI 401 / 429 त्रुटिहरू                   | जाँच गर्नुहोस् `OPENAI_API_KEY` मान / अनुरोध दर सीमाहरू।             |
| Conda ले अनुरोध गरिएको Python फेला पार्न सक्दैन    | चयन गरिएको च्यानलमा उपलब्ध संस्करणहरू जाँच गर्नुहोस्, वा Python.org को संस्करणका लागि विकल्प A प्रयोग गर्नुहोस्। |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->