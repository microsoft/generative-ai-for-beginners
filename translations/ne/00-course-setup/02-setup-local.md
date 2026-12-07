# स्थानीय सेटअप 🖥️

**यदि तपाईं सबै कुरा आफ्नै ल्यापटपमा चलाउन चाहनुहुन्छ भने यो मार्गदर्शिका प्रयोग गर्नुहोस्.**   
तपाईंसँग दुई विकल्प छन्: **(A) नेटिभ Python + virtual-env** वा **(B) Docker सहितको VS Code Dev Container**.  
जुन सजिलो लाग्छ त्यही रोज्नुहोस्—दुवैले उही पाठहरूमा पुर्‍याउँछन्।

## 1. आवश्यक पूर्वाधारहरू

| उपकरण               | संस्करण / टिप्पणीहरू                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (यहाँबाट प्राप्त गर्नुहोस् <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) पाठ 6-9 र 11 का TypeScript नमुनाहरूका लागि |
| **Git**            | नवीनतम (Xcode सँग आउँछ / Git for Windows / Linux प्याकेज प्रबन्धक)                   |
| **VS Code**        | वैकल्पिक तर सिफारिस गरिएको <https://code.visualstudio.com>                             |
| **Docker Desktop** | *केवल* विकल्प B का लागि। निःशुल्क इन्स्टल: <https://docs.docker.com/desktop/>                |

> 💡 **सुझाव** – टर्मिनलमा उपकरणहरू प्रमाणित गर्नुहोस्:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript नमुनाहरूका लागि, डिपेन्डेन्सीहरू इन्स्टल गर्नुअघि `node --version` जाँच गर्नुहोस्। प्रत्येक नमुना डाइरेक्टरीमा चलाउनुहोस् `npm ci`, `npm run build`, र `npm start`। समावेश गरिएको TypeScript 5 कम्पाइलर नै राख्नुहोस्: नमुनाहरूले प्रयोग गर्छन् `ts-node`, जसलाई TypeScript 7 ले उपलब्ध नगराउने कम्पाइलर API चाहिन्छ।

## 2. विकल्प A – नेटिभ Python (सबैभन्दा छिटो)

### चरण 1 यो रिपोजिटरी क्लोन गर्नुहोस्

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### चरण 2 भर्चुअल वातावरण सिर्जना र सक्रिय गर्नुहोस्

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ अब प्रम्प्ट यसबाट सुरु हुनुपर्छ (.venv)—यसको अर्थ तपाईं वातावरणभित्र हुनुहुन्छ।

### चरण 3 डिपेन्डेन्सीहरू इन्स्टल गर्नुहोस्

```bash
pip install -r requirements.txt
```

खण्ड 3 मा जानुहोस्: [API कुञ्जीहरू](#3-add-your-api-keys)

## 2. विकल्प B – VS Code Dev Container (Docker)

हामीले यो रिपोजिटरी र पाठ्यक्रम एउटा [डेभलपमेन्ट कन्टेनर](https://containers.dev?WT.mc_id=academic-105485-koreyst) सहित सेटअप गरेका छौँ, जसमा Python3, .NET, Node.js र Java विकासलाई समर्थन गर्न सक्ने Universal रनटाइम छ। सम्बन्धित कन्फिगरेसन यो `devcontainer.json` फाइलमा परिभाषित गरिएको छ, जुन यस रिपोजिटरीको मूल स्थानमा रहेको `.devcontainer/` फोल्डरमा छ।

>**यो किन रोज्ने?**
>Codespaces जस्तै वातावरण; डिपेन्डेन्सीहरूमा असङ्गति हुँदैन।

### चरण 0 थप उपकरणहरू इन्स्टल गर्नुहोस्

Docker Desktop – यो ```docker --version``` काम गर्छ भनेर पुष्टि गर्नुहोस्।
VS Code Remote – Containers एक्सटेन्सन (ID: ms-vscode-remote.remote-containers).

### चरण 1 VS Code मा रिपोजिटरी खोल्नुहोस्

File ▸ Open Folder… → generative-ai-for-beginners

VS Code ले .devcontainer पत्ता लगाउँछ/ र प्रम्प्ट देखाउँछ।

### चरण 2 कन्टेनरमा पुनः खोल्नुहोस्

“Reopen in Container” मा क्लिक गर्नुहोस्। Docker ले इमेज निर्माण गर्छ (पहिलो पटक करिब 3 मिनेट).
टर्मिनल प्रम्प्ट देखिँदा तपाईं कन्टेनरभित्र हुनुहुन्छ।

## 2. विकल्प C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) यो इन्स्टल गर्न प्रयोग हुने हलुका इन्स्टलर हो: [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python र केही प्याकेजहरू।
Conda आफैँमा एउटा प्याकेज प्रबन्धक हो, जसले विभिन्न Python [**भर्चुअल वातावरणहरू**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) र प्याकेजहरू सेटअप गर्न तथा तिनबीच परिवर्तन गर्न सजिलो बनाउँछ। यसले यसमार्फत उपलब्ध नभएका प्याकेजहरू इन्स्टल गर्न पनि मद्दत गर्छ: `pip`.

### चरण 0 Miniconda इन्स्टल गर्नुहोस्

सेटअप गर्न यो [MiniConda इन्स्टलेसन मार्गदर्शिका](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) अनुसरण गर्नुहोस्।

```bash
conda --version
```

### चरण 1 भर्चुअल वातावरण सिर्जना गर्नुहोस्

नयाँ वातावरण फाइल सिर्जना गर्नुहोस् (*environment.yml*)। यदि तपाईं Codespaces प्रयोग गरेर सँगसँगै अभ्यास गर्दै हुनुहुन्छ भने यसलाई यो `.devcontainer` डाइरेक्टरीभित्र सिर्जना गर्नुहोस्, यसरी `.devcontainer/environment.yml`.

### चरण 2 वातावरण फाइलमा सामग्री थप्नुहोस्

निम्न स्निपेट आफ्नो यसमा थप्नुहोस्  `environment.yml`

```yml
name: <environment-name>
channels:
 - defaults
 - microsoft
dependencies:
- python=<python-version>
- openai
- python-dotenv
- pip
- pip:
    - azure-ai-ml

```

### चरण 3 आफ्नो Conda वातावरण सिर्जना गर्नुहोस्

तलका कमान्डहरू आफ्नो कमान्ड लाइनमा चलाउनुहोस्/टर्मिनल

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

कुनै समस्या आएमा [Conda वातावरण मार्गदर्शिका](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) हेर्नुहोस्।

## 2 विकल्प D – Classic Jupyter / Jupyter Lab (तपाईंको ब्राउजरमा)

> **यो कसका लागि हो?**  
> क्लासिक Jupyter इन्टरफेस मन पराउने वा VS Code बिना नोटबुकहरू चलाउन चाहने जोकोहीका लागि।  

### चरण 1 Jupyter इन्स्टल भएको सुनिश्चित गर्नुहोस्

Jupyter स्थानीय रूपमा सुरु गर्न टर्मिनलमा जानुहोस्/कमान्ड लाइन, पाठ्यक्रम डाइरेक्टरीमा जानुहोस् र चलाउनुहोस्:

```bash
jupyter notebook
```

वा

```bash
jupyterhub
```

यसले Jupyter इन्स्टेन्स सुरु गर्नेछ र त्यसमा पहुँच गर्ने URL कमान्ड लाइन विन्डोमा देखिनेछ।

URL खोलिसकेपछि तपाईंले पाठ्यक्रमको रूपरेखा देख्नुपर्छ र कुनै पनि `*.ipynb` फाइलमा जान सक्नुहुन्छ। उदाहरणका लागि, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. आफ्ना API कुञ्जीहरू थप्नुहोस्

कुनै पनि प्रकारको एप्लिकेसन बनाउँदा आफ्ना API कुञ्जीहरू सुरक्षित राख्नु महत्त्वपूर्ण हुन्छ। हामी कुनै पनि API कुञ्जी सिधै तपाईंको कोडमा नराख्न सिफारिस गर्छौँ। ती विवरण सार्वजनिक रिपोजिटरीमा कमिट गर्दा सुरक्षा समस्या हुन सक्छ र दुर्भावनापूर्ण व्यक्तिले प्रयोग गरेमा अनावश्यक खर्चसमेत हुन सक्छ।
Python का लागि `.env` फाइल सिर्जना गर्ने र आफ्नो Microsoft Foundry Models प्रमाणीकरण विवरण थप्ने चरणबद्ध मार्गदर्शिका यहाँ छ:

> **नोट:** यस मार्गदर्शिकाले प्रयोग गर्छ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [पाठ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) का लागि Python 3.11+ आवश्यक पर्छ र यसले मोडेल API कुञ्जीको सट्टा Microsoft Entra ID प्रमाणीकरण प्रयोग गर्छ; त्यसै पाठको स्थानीय सेटअप अनुसरण गर्नुहोस्। पूर्ण रूपमा अफलाइन काम गर्न चाहनुहुन्छ? हेर्नुहोस् [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **आफ्नो परियोजना डाइरेक्टरीमा जानुहोस्**: आफ्नो टर्मिनल वा कमान्ड प्रम्प्ट खोल्नुहोस् र जहाँ `.env` फाइल सिर्जना गर्न चाहनुहुन्छ, आफ्नो परियोजनाको मूल डाइरेक्टरीमा जानुहोस्।

   ```bash
   cd path/to/your/project
   ```

2. **सिर्जना गर्नुहोस् `.env` फाइल**: आफ्नो मनपर्ने टेक्स्ट सम्पादक प्रयोग गरेर यस नामको नयाँ फाइल सिर्जना गर्नुहोस् `.env`। यदि तपाईं कमान्ड लाइन प्रयोग गर्दै हुनुहुन्छ भने यो प्रयोग गर्न सक्नुहुन्छ `touch` (Unix-आधारित प्रणालीहरूमा) वा `echo` (Windows मा):

   Unix-आधारित प्रणालीहरू:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **सम्पादन गर्नुहोस् `.env` फाइल**: यो खोल्नुहोस् `.env` फाइललाई टेक्स्ट सम्पादकमा (जस्तै, VS Code, Notepad++, वा अन्य कुनै सम्पादक)। प्लेसहोल्डरहरूलाई आफ्नो वास्तविक Microsoft Foundry परियोजना एन्डपोइन्ट र API कुञ्जीले प्रतिस्थापन गर्दै फाइलमा निम्न लाइनहरू थप्नुहोस्:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फाइल सेभ गर्नुहोस्**: परिवर्तनहरू सेभ गर्नुहोस् र टेक्स्ट सम्पादक बन्द गर्नुहोस्।

5. **इन्स्टल गर्नुहोस् `python-dotenv`**: यदि पहिले नै गर्नुभएको छैन भने, तपाईंले यो इन्स्टल गर्नुपर्छ `python-dotenv` प्याकेज, जसले यसबाट वातावरण चरहरू `.env` फाइलबाट तपाईंको Python एप्लिकेसनमा लोड गर्छ। यसलाई प्रयोग गरेर इन्स्टल गर्न सक्नुहुन्छ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **आफ्नो Python स्क्रिप्टमा वातावरण चरहरू लोड गर्नुहोस्**: आफ्नो Python स्क्रिप्टमा यो `python-dotenv` प्याकेज प्रयोग गरी यसबाट वातावरण चरहरू लोड गर्नुहोस् `.env` फाइलबाट:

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

यति नै हो! तपाईंले सफलतापूर्वक `.env` फाइल सिर्जना गर्नुभयो, आफ्नो Microsoft Foundry Models प्रमाणीकरण विवरण थप्नुभयो र त्यसलाई आफ्नो Python एप्लिकेसनमा लोड गर्नुभयो।

🔐 .env कहिल्यै कमिट नगर्नुहोस्—यो पहिले नै .gitignore मा छ।
प्रदायकसम्बन्धी पूरा निर्देशन यहाँ छन् [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. अब के गर्ने?

| म चाहन्छु…          | यहाँ जानुहोस्…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| पाठ 1 सुरु गर्ने      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM प्रदायक सेटअप गर्ने | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| अन्य सिक्नेहरूसँग भेट्ने | [हाम्रो Discord मा सामेल हुनुहोस्](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. समस्या निवारण

| समस्या                                   | समाधान                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python लाई PATH मा थप्नुहोस् वा इन्स्टल गरेपछि टर्मिनल पुनः खोल्नुहोस्            |
| `pip` wheels निर्माण गर्न सकिँदैन (Windows)       | `pip install --upgrade pip setuptools wheel` त्यसपछि पुनः प्रयास गर्नुहोस्।        |
| `ModuleNotFoundError: dotenv`             | चलाउनुहोस् `pip install -r requirements.txt` (वातावरण इन्स्टल गरिएको थिएन).   |
| Docker निर्माण असफल हुन्छ *ठाउँ बाँकी छैन*        | Docker Desktop ▸ *Settings* ▸ *Resources* → डिस्कको आकार बढाउनुहोस्। |
| VS Code ले बारम्बार पुनः खोल्न भनिरहन्छ         | दुवै विकल्प सक्रिय हुन सक्छन्; एउटा छान्नुहोस् (venv **वा** कन्टेनर)|
| OpenAI 401 / 429 त्रुटिहरू                   | जाँच गर्नुहोस् `OPENAI_API_KEY` मान / अनुरोध दर सीमाहरू।             |
| Conda प्रयोग गर्दा त्रुटिहरू                        | यसको प्रयोग गरेर Microsoft AI लाइब्रेरीहरू इन्स्टल गर्नुहोस् `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->