# स्थानीय सेटअप 🖥️

**अगर आप सब कुछ अपने लैपटॉप पर चलाना पसंद करते हैं, तो इस गाइड का उपयोग करें।**   
आपके पास दो रास्ते हैं: **(A) नेटिव Python + वर्चुअल एनवायरनमेंट** या **(B) Docker के साथ VS Code Dev Container**.  
जो आपको आसान लगे, वही चुनें—दोनों से आपको वही पाठ मिलेंगे।

## 1. पूर्वापेक्षाएँ

| टूल               | वर्ज़न / नोट्स                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (इसे यहाँ से प्राप्त करें <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) पाठ 6-9 और 11 के TypeScript नमूनों के लिए |
| **Git**            | नवीनतम (Xcode के साथ आता है / Windows के लिए Git / Linux पैकेज मैनेजर)                   |
| **VS Code**        | वैकल्पिक, लेकिन अनुशंसित <https://code.visualstudio.com>                             |
| **Docker Desktop** | *केवल* विकल्प B के लिए। मुफ़्त इंस्टॉल: <https://docs.docker.com/desktop/>                |

> 💡 **सुझाव** – टर्मिनल में टूल सत्यापित करें:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript नमूनों के लिए, जाँचें `node --version` डिपेंडेंसी इंस्टॉल करने से पहले। हर नमूना डायरेक्टरी में चलाएँ `npm ci`, `npm run build`और `npm start`शामिल TypeScript 5 कंपाइलर को बनाए रखें: नमूने उपयोग करते हैं `ts-node`, जिसके लिए ऐसे कंपाइलर API की ज़रूरत है जो TypeScript 7 में उपलब्ध नहीं है।

## 2. विकल्प A – नेटिव Python (सबसे तेज़)

### चरण 1 इस repo को क्लोन करें

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### चरण 2 वर्चुअल एनवायरनमेंट बनाएँ और सक्रिय करें

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ प्रॉम्प्ट अब इससे शुरू होना चाहिए (.venv)—इसका मतलब है कि आप एनवायरनमेंट के अंदर हैं।

### चरण 3 डिपेंडेंसी इंस्टॉल करें

```bash
pip install -r requirements.txt
```

अनुभाग 3 पर जाएँ: [API keys](#3-add-your-api-keys)

## 2. विकल्प B – VS Code Dev Container (Docker)

हमने इस repo और कोर्स को एक [डेवलपमेंट कंटेनर](https://containers.dev?WT.mc_id=academic-105485-koreyst) के साथ सेटअप किया है, जिसमें Python3, .NET, Node.js और Java डेवलपमेंट के लिए उपयुक्त यूनिवर्सल रनटाइम है। इससे संबंधित कॉन्फ़िगरेशन इस `devcontainer.json` फ़ाइल में परिभाषित है, जो इस repo की रूट `.devcontainer/` डायरेक्टरी में मौजूद है।

>**इसे क्यों चुनें?**
>Codespaces जैसा ही एनवायरनमेंट; डिपेंडेंसी में कोई अंतर नहीं।

### चरण 0 अतिरिक्त चीज़ें इंस्टॉल करें

Docker Desktop – पुष्टि करें कि ```docker --version``` काम करता है।
VS Code Remote – Containers एक्सटेंशन (ID: ms-vscode-remote.remote-containers).

### चरण 1 VS Code में repo खोलें

File ▸ Open Folder… → generative-ai-for-beginners

VS Code को .devcontainer का पता चलता है/ और एक प्रॉम्प्ट दिखाई देता है।

### चरण 2 कंटेनर में फिर से खोलें

“Reopen in Container” पर क्लिक करें। Docker इमेज बनाता है (पहली बार ≈ 3 मिनट).
टर्मिनल प्रॉम्प्ट दिखाई देने पर, आप कंटेनर के अंदर होते हैं।

## 2. विकल्प C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) इंस्टॉल करने के लिए एक हल्का इंस्टॉलर है [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, और कुछ पैकेज।
Conda स्वयं एक पैकेज मैनेजर है, जिससे अलग-अलग Python [**वर्चुअल एनवायरनमेंट**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) और पैकेजों के बीच सेटअप करना और स्विच करना आसान हो जाता है। यह उन पैकेजों को इंस्टॉल करने के लिए भी उपयोगी है जो `pip`.

### चरण 0 Miniconda इंस्टॉल करें

इसे सेटअप करने के लिए [MiniConda इंस्टॉलेशन गाइड](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) का पालन करें।

```bash
conda --version
```

### चरण 1 वर्चुअल एनवायरनमेंट बनाएँ

एक नई एनवायरनमेंट फ़ाइल बनाएँ (*environment.yml*). अगर आप Codespaces का उपयोग करके साथ-साथ कर रहे हैं, तो इसे `.devcontainer` डायरेक्टरी में बनाएँ, यानी `.devcontainer/environment.yml`.

### चरण 2 अपनी एनवायरनमेंट फ़ाइल में सामग्री भरें

अपने  `environment.yml`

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

### चरण 3 अपना Conda एनवायरनमेंट बनाएँ

नीचे दिए गए कमांड अपनी कमांड लाइन/टर्मिनल

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

में चलाएँ। अगर आपको कोई समस्या आती है, तो [Conda एनवायरनमेंट गाइड](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) देखें।

## 2. विकल्प D – क्लासिक Jupyter / Jupyter Lab (आपके ब्राउज़र में)

> **यह किसके लिए है?**  
> उन सभी के लिए जिन्हें क्लासिक Jupyter इंटरफ़ेस पसंद है या जो VS Code के बिना नोटबुक चलाना चाहते हैं।  

### चरण 1 सुनिश्चित करें कि Jupyter इंस्टॉल है

Jupyter को स्थानीय रूप से शुरू करने के लिए, टर्मिनल/कमांड लाइन पर जाएँ, कोर्स डायरेक्टरी में जाएँ और यह चलाएँ:

```bash
jupyter notebook
```

या

```bash
jupyterhub
```

इससे Jupyter इंस्टेंस शुरू होगा और इसे एक्सेस करने का URL कमांड लाइन विंडो में दिखाई देगा।

URL खोलने के बाद, आपको कोर्स की रूपरेखा दिखनी चाहिए और आप किसी भी `*.ipynb` फ़ाइल पर जा सकेंगे। उदाहरण के लिए, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. अपनी API Keys जोड़ें

किसी भी प्रकार का एप्लिकेशन बनाते समय अपनी API keys को सुरक्षित रखना ज़रूरी है। हमारा सुझाव है कि किसी भी API key को सीधे अपने कोड में न रखें। इन जानकारियों को सार्वजनिक repo में कमिट करने से सुरक्षा संबंधी समस्याएँ हो सकती हैं और किसी दुर्भावनापूर्ण व्यक्ति के इस्तेमाल करने पर अनचाहे खर्च भी हो सकते हैं।
यहाँ इसे बनाने के लिए चरण-दर-चरण गाइड दी गई है: `.env` Python के लिए फ़ाइल बनाएँ और अपने Microsoft Foundry Models क्रेडेंशियल जोड़ें:

> **नोट:** इस गाइड में उपयोग किया गया है [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [पाठ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) के लिए Python 3.11+ आवश्यक है और इसमें model API keys के बजाय Microsoft Entra ID प्रमाणीकरण का उपयोग होता है; उस पाठ के स्थानीय सेटअप का पालन करें। पूरी तरह ऑफ़लाइन काम करना पसंद है? देखें [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **अपने प्रोजेक्ट की डायरेक्टरी पर जाएँ**: अपना टर्मिनल या कमांड प्रॉम्प्ट खोलें और अपने प्रोजेक्ट की उस रूट डायरेक्टरी पर जाएँ जहाँ आप `.env` फ़ाइल बनाना चाहते हैं।

   ```bash
   cd path/to/your/project
   ```

2. **फ़ाइल `.env` बनाएँ**: अपनी पसंद के टेक्स्ट एडिटर का उपयोग करके इस नाम की नई फ़ाइल बनाएँ `.env`. अगर आप कमांड लाइन का उपयोग कर रहे हैं, तो आप यह इस्तेमाल कर सकते हैं `touch` (Unix-आधारित सिस्टम पर) या `echo` (Windows पर):

   Unix-आधारित सिस्टम:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **फ़ाइल में बदलाव करें `.env` फ़ाइल**: `.env` फ़ाइल को टेक्स्ट एडिटर में खोलें (जैसे VS Code, Notepad++, या कोई अन्य एडिटर). फ़ाइल में नीचे दी गई पंक्तियाँ जोड़ें और प्लेसहोल्डर की जगह अपने Microsoft Foundry प्रोजेक्ट का वास्तविक एंडपॉइंट और API key डालें:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फ़ाइल सेव करें**: बदलाव सेव करें और टेक्स्ट एडिटर बंद करें।

5. **इंस्टॉल करें `python-dotenv`**: अगर आपने पहले से इंस्टॉल नहीं किया है, तो आपको यह इंस्टॉल करना होगा `python-dotenv` पैकेज, ताकि एनवायरनमेंट वेरिएबल को `.env` फ़ाइल से अपने Python एप्लिकेशन में लोड किया जा सके। आप इसे इस कमांड से इंस्टॉल कर सकते हैं `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **अपनी Python स्क्रिप्ट में एनवायरनमेंट वेरिएबल लोड करें**: अपनी Python स्क्रिप्ट में, इसका उपयोग करें `python-dotenv` पैकेज, ताकि एनवायरनमेंट वेरिएबल को `.env` फ़ाइल से लोड किया जा सके:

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

बस, हो गया! आपने सफलतापूर्वक `.env` फ़ाइल बनाई, उसमें Microsoft Foundry Models क्रेडेंशियल जोड़े और उन्हें अपने Python एप्लिकेशन में लोड किया।

🔐 .env को कभी कमिट न करें—यह पहले से ही .gitignore में है।
प्रदाता के पूरे निर्देश यहाँ उपलब्ध हैं [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. अब आगे क्या?

| मैं चाहता/चाहती हूँ…          | यहाँ जाएँ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| पाठ 1 शुरू करें      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM प्रदाता सेटअप करें | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| दूसरे शिक्षार्थियों से मिलें | [हमारे Discord से जुड़ें](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. समस्या निवारण

| समस्या                                   | समाधान                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python को PATH में जोड़ें या इंस्टॉल करने के बाद टर्मिनल फिर से खोलें            |
| `pip` wheels नहीं बना सकते (Windows)       | `pip install --upgrade pip setuptools wheel` फिर से कोशिश करें।        |
| `ModuleNotFoundError: dotenv`             | चलाएँ `pip install -r requirements.txt` (env इंस्टॉल नहीं हुआ था).   |
| Docker बिल्ड विफल हो जाता है *जगह ख़त्म हो गई*        | Docker Desktop ▸ *सेटिंग्स* ▸ *संसाधन* → डिस्क का आकार बढ़ाएँ। |
| VS Code बार-बार फिर से खोलने का प्रॉम्प्ट देता है         | हो सकता है दोनों विकल्प सक्रिय हों; इनमें से एक चुनें (venv **या** कंटेनर)|
| OpenAI 401 / 429 त्रुटियाँ                   | जाँचें `OPENAI_API_KEY` वैल्यू / अनुरोध की दर सीमाएँ।             |
| Conda का उपयोग करते समय त्रुटियाँ                        | Microsoft AI लाइब्रेरी इंस्टॉल करें `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->