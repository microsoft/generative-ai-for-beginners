# स्थानीय सेटअप 🖥️

**अगर आप सब कुछ अपने लैपटॉप पर चलाना पसंद करते हैं, तो इस गाइड का उपयोग करें.**   
आपके पास दो विकल्प हैं: **(A) नेटिव Python + वर्चुअल एनवायरनमेंट** या **(B) Docker के साथ VS Code Dev Container**.  
जो विकल्प आसान लगे, उसे चुनें—दोनों से आप उन्हीं पाठों तक पहुँचेंगे।

**स्थानीय कोड और स्थानीय इन्फ़रेंस अलग-अलग हैं.** नीचे दिए गए विकल्प पाठ्यक्रम के
टूल आपकी मशीन पर इंस्टॉल करते हैं; क्लाउड के उदाहरणों के लिए अब भी संबंधित प्रदाता की ज़रूरत होगी। डिवाइस पर
इन्फ़रेंस के लिए, नेटिव एनवायरनमेंट और [Foundry Local का निदान](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
का उपयोग करें। Codespaces आपके लैपटॉप के loopback पते तक नहीं पहुँच सकता, और कंटेनर का
`localhost` उस कंटेनर को संदर्भित करता है, होस्ट मशीन को नहीं।

## 1. पूर्वापेक्षाएँ

| टूल               | संस्करण / नोट्स                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) अनुशंसित; न्यूनतम Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) पाठ 6-9 और 11 के TypeScript नमूनों के लिए |
| **Git**            | नवीनतम (Xcode के साथ आता है / Windows के लिए Git / Linux पैकेज प्रबंधक)                   |
| **VS Code**        | वैकल्पिक, लेकिन अनुशंसित <https://code.visualstudio.com>                             |
| **Docker Desktop** | *केवल* विकल्प B के लिए। मुफ़्त इंस्टॉल: <https://docs.docker.com/desktop/>                |

> 💡 **सुझाव** – टर्मिनल में टूल की जाँच करें:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript नमूनों के लिए, निर्भरताएँ इंस्टॉल करने से पहले `node --version` जाँचें। हर नमूना डायरेक्टरी में चलाएँ `npm ci`, `npm run build`, और `npm start`। शामिल TypeScript 5 कंपाइलर को बनाए रखें: नमूने `ts-node`का उपयोग करते हैं, जिसके लिए ऐसे कंपाइलर API की ज़रूरत होती है जो TypeScript 7 में उपलब्ध नहीं है।

Python 3.14 को Python प्रोजेक्ट से बग फ़िक्स और सुरक्षा फ़िक्स मिलते हैं। Python
3.12 और 3.13 को सुरक्षा फ़िक्स मिलते रहेंगे, लेकिन नए एनवायरनमेंट के लिए ये अनुशंसित
शुरुआती विकल्प नहीं हैं। नया इंटरप्रेटर चुनते समय [Python संस्करण की स्थिति](https://devguide.python.org/versions/)
देखें।

यह मानने के बजाय कि Python की हर नई रिलीज़ में हर पाठ के लिए पैकेज उपलब्ध होंगे, अनुशंसित संस्करण से शुरुआत करें।
विशेष रूप से, पाठ 20 में उपयोग की जाने वाली FAISS लाइब्रेरी
के लिए आपके Python संस्करण और ऑपरेटिंग सिस्टम का संगत बिल्ड ज़रूरी है।

## 2. विकल्प A – नेटिव Python (सबसे तेज़)

### चरण 1 इस repo को क्लोन करें

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### चरण 2 वर्चुअल एनवायरनमेंट बनाएँ और सक्रिय करें

पहले, चलाएँ `python --version` यह देखने के लिए कि आपका टर्मिनल कौन-सा इंटरप्रेटर उपयोग कर रहा है।
अगर आप किसी मौजूदा एनवायरनमेंट को अपग्रेड कर रहे हैं, तो पुराने एनवायरनमेंट की कॉपी बनाने के बजाय नए Python इंस्टॉलेशन से नया एनवायरनमेंट बनाएँ।
एक वर्चुअल एनवायरनमेंट
इस पाठ्यक्रम के पैकेजों को दूसरे प्रोजेक्टों से अलग रखता है।

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ प्रॉम्प्ट अब इससे शुरू होना चाहिए (.venv)—इसका मतलब है कि आप एनवायरनमेंट के अंदर हैं।

### चरण 3 निर्भरताएँ इंस्टॉल करें

```bash
python -m pip install -r requirements.txt
python -m pip check
```

अगर किसी पाठ की अपनी `requirements.txt`फ़ाइल है, तो उस पाठ के लिए अलग वर्चुअल एनवायरनमेंट बनाएँ
और उसकी जगह वह फ़ाइल इंस्टॉल करें। इससे उसके SDK संस्करण साथ रहते हैं;
उदाहरण के लिए, पाठ 17 में अलग से पिन किया गया Agent Framework स्टैक इस्तेमाल होता है।

API कुंजियों [पर अनुभाग 3 पर जाएँ](#3-add-your-api-keys)

## 2. विकल्प B – VS Code Dev Container (Docker)

हमने इस repo और पाठ्यक्रम को एक [डेवलपमेंट कंटेनर](https://containers.dev?WT.mc_id=academic-105485-koreyst) के साथ सेट अप किया है, जो Universal इमेज के .NET, Node.js और Java टूल बनाए रखता है और Python 3.14.11 चुनता है। कॉन्फ़िगरेशन यहाँ है `.devcontainer/devcontainer.json`। नोटबुक खोलते समय, चुनें **Python (GenAI पाठ्यक्रम)** कर्नेल।

>**इसे क्यों चुनें?**
>Codespaces जैसा ही एनवायरनमेंट; निर्भरताओं में कोई अंतर नहीं।

### चरण 0 अतिरिक्त चीज़ें इंस्टॉल करें

Docker Desktop—पुष्टि करें कि ```docker --version``` काम करता है।
VS Code Remote – Containers एक्सटेंशन (ID: ms-vscode-remote.remote-containers).

### चरण 1 VS Code में repo खोलें

File ▸ Open Folder… → generative-ai-for-beginners

VS Code .devcontainer का पता लगाता है/ और एक प्रॉम्प्ट दिखाता है।

### चरण 2 कंटेनर में फिर से खोलें

“Reopen in Container” पर क्लिक करें। पहले बिल्ड में कई मिनट लग सकते हैं, क्योंकि इस दौरान Python और पाठ्यक्रम के पैकेज इंस्टॉल होते हैं।
टर्मिनल प्रॉम्प्ट दिखाई देने पर, आप कंटेनर के अंदर होंगे।

## 2. विकल्प C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) इंस्टॉल करने के लिए एक हल्का इंस्टॉलर [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)है, जो Python के साथ-साथ कुछ पैकेज भी इंस्टॉल करता है।
Conda स्वयं एक पैकेज प्रबंधक है, जिससे अलग-अलग Python [**वर्चुअल एनवायरनमेंट**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) और पैकेजों के बीच सेटअप करना और स्विच करना आसान होता है। यह उन पैकेजों को इंस्टॉल करने में भी काम आता है जो इनके ज़रिए उपलब्ध नहीं हैं `pip`.

### चरण 0 Miniconda इंस्टॉल करें

इसे सेट अप करने के लिए [MiniConda इंस्टॉलेशन गाइड](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) का पालन करें।

```bash
conda --version
```

### चरण 1 वर्चुअल एनवायरनमेंट बनाएँ

दिया गया `.devcontainer/environment.yml` फ़ाइल repo के रूट से इस्तेमाल करें।

### चरण 2 अपनी एनवायरनमेंट फ़ाइल भरें

यह फ़ाइल Conda के `defaults`
चैनल में उपलब्ध नवीनतम Python 3.14 पैच चुनती है। Conda पैकेज Python.org की रिलीज़ के बाद उपलब्ध हो सकते हैं; अगर आपको तुरंत ठीक Python 3.14.11 इंटरप्रेटर चाहिए, तो विकल्प A इस्तेमाल करें।
का चैनल चुनती है। Conda पैकेज Python.org की रिलीज़ के बाद उपलब्ध हो सकते हैं; अगर आपको तुरंत ठीक Python 3.14.11 इंटरप्रेटर चाहिए, तो विकल्प A इस्तेमाल करें।

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### चरण 3 अपना Conda एनवायरनमेंट बनाएँ

नीचे दिए गए कमांड अपनी कमांड लाइन/टर्मिनल में चलाएँ

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

अगर कोई समस्या आए, तो [Conda एनवायरनमेंट गाइड](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) देखें।

## 2. विकल्प D – क्लासिक Jupyter / Jupyter Lab (आपके ब्राउज़र में)

> **यह किसके लिए है?**  
> उन सभी के लिए जिन्हें क्लासिक Jupyter इंटरफ़ेस पसंद है या जो VS Code के बिना नोटबुक चलाना चाहते हैं।  

### चरण 1 सुनिश्चित करें कि Jupyter इंस्टॉल है

Jupyter को स्थानीय रूप से शुरू करने के लिए, टर्मिनल/कमांड लाइन पर जाएँ, पाठ्यक्रम डायरेक्टरी में जाएँ और यह कमांड चलाएँ:

```bash
jupyter notebook
```

या

```bash
jupyterhub
```

इससे Jupyter इंस्टेंस शुरू होगा और उस तक पहुँचने का URL कमांड लाइन विंडो में दिखाई देगा।

URL पर जाने के बाद, आपको पाठ्यक्रम की रूपरेखा दिखाई देनी चाहिए और किसी भी `*.ipynb` फ़ाइल पर जा सकना चाहिए। उदाहरण के लिए, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. अपनी API कुंजियाँ जोड़ें

किसी भी प्रकार का एप्लिकेशन बनाते समय अपनी API कुंजियों को सुरक्षित रखना महत्वपूर्ण है। हमारा सुझाव है कि API कुंजियाँ सीधे अपने कोड में न रखें। इन विवरणों को सार्वजनिक repo में कमिट करने से सुरक्षा संबंधी समस्याएँ हो सकती हैं और किसी दुर्भावनापूर्ण व्यक्ति द्वारा उनके इस्तेमाल से अनचाहे खर्च भी हो सकते हैं।
यहाँ बनाने का चरण-दर-चरण तरीका दिया गया है कि कैसे एक `.env` फ़ाइल बनाएँ और उसमें अपने Microsoft Foundry Models क्रेडेंशियल जोड़ें:

> **ध्यान दें:** यह अनुभाग कुंजी-आधारित [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) उदाहरणों को कॉन्फ़िगर करता है। अगर आपका संसाधन API कुंजियाँ बंद रखता है, तो केवल पाठ्यक्रम के लिए कुंजियाँ सक्षम न करें: इसके बजाय [बिना कुंजी वाला पाठ 06 सेटअप](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) या [पाठ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)का उपयोग करें। Foundry Local को क्लाउड कुंजी की ज़रूरत नहीं होती, लेकिन शुरुआती मॉडल/रनटाइम डाउनलोड के लिए नेटवर्क कनेक्शन चाहिए और इसके प्रीव्यू समर्थन की अवधि की पुष्टि नहीं हुई है।

1. **अपनी प्रोजेक्ट डायरेक्टरी पर जाएँ**: अपना टर्मिनल या कमांड प्रॉम्प्ट खोलें और अपने प्रोजेक्ट की रूट डायरेक्टरी पर जाएँ, जहाँ आप `.env` फ़ाइल बनाना चाहते हैं।

   ```bash
   cd path/to/your/project
   ```

2. **यह `.env` फ़ाइल बनाएँ**: अपना पसंदीदा टेक्स्ट एडिटर इस्तेमाल करके इस नाम से नई फ़ाइल बनाएँ `.env`। अगर आप कमांड लाइन इस्तेमाल कर रहे हैं, तो आप यह कमांड इस्तेमाल कर सकते हैं `touch` (Unix-आधारित सिस्टम पर) या `echo` (Windows पर):

   Unix-आधारित सिस्टम:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **यह `.env` फ़ाइल संपादित करें**: इस `.env` फ़ाइल को टेक्स्ट एडिटर में खोलें (जैसे VS Code, Notepad++ या कोई अन्य एडिटर)। फ़ाइल में नीचे दी गई पंक्तियाँ जोड़ें और placeholder की जगह अपने Microsoft Foundry प्रोजेक्ट का endpoint और API key डालें:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फ़ाइल सहेजें**: बदलाव सहेजें और टेक्स्ट एडिटर बंद करें।

5. **इंस्टॉल करें `python-dotenv`**: अगर आपने पहले से इंस्टॉल नहीं किया है, तो आपको `python-dotenv` पैकेज इंस्टॉल करना होगा, ताकि आप एनवायरनमेंट वेरिएबल को `.env` फ़ाइल से अपने Python एप्लिकेशन में लोड कर सकें। इसे इस कमांड से इंस्टॉल कर सकते हैं `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **अपनी Python स्क्रिप्ट में एनवायरनमेंट वेरिएबल लोड करें**: अपनी Python स्क्रिप्ट में, `python-dotenv` पैकेज का उपयोग करके एनवायरनमेंट वेरिएबल को `.env` फ़ाइल से लोड करें:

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

बस, हो गया! आपने सफलतापूर्वक एक `.env` फ़ाइल बनाई, अपने Microsoft Foundry Models क्रेडेंशियल जोड़े और उन्हें अपने Python एप्लिकेशन में लोड किया।

🔐 .env को कभी कमिट न करें—यह पहले से ही .gitignore में है।
प्रदाता के लिए पूरे निर्देश यहाँ हैं [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. आगे क्या करें?

| मैं चाहता/चाहती हूँ…          | यहाँ जाएँ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| पाठ 1 शुरू करें      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM प्रदाता सेट अप करें | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| अन्य शिक्षार्थियों से मिलें | [हमारे Discord से जुड़ें](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. समस्या निवारण

| लक्षण                                   | समाधान                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python को PATH में जोड़ें या इंस्टॉलेशन के बाद टर्मिनल फिर से खोलें            |
| `pip` wheels बिल्ड नहीं हो पा रहे (Windows)       | `pip install --upgrade pip setuptools wheel` और फिर दोबारा कोशिश करें।        |
| `ModuleNotFoundError: dotenv`             | चलाएँ `pip install -r requirements.txt` (एनवायरनमेंट इंस्टॉल नहीं किया गया था).   |
| Docker बिल्ड विफल हो जाता है *खाली जगह नहीं बची*        | Docker Desktop ▸ *Settings* ▸ *Resources* → डिस्क का आकार बढ़ाएँ। |
| VS Code बार-बार फिर से खोलने के लिए कहता है         | हो सकता है कि दोनों विकल्प सक्रिय हों; इनमें से एक चुनें (venv **या** कंटेनर)|
| OpenAI 401 / 429 त्रुटियाँ                   | जाँचें `OPENAI_API_KEY` मान / अनुरोध की दर सीमाएँ।             |
| Conda को अनुरोधित Python संस्करण नहीं मिल रहा    | चुने गए चैनल में उपलब्ध संस्करण जाँचें, या Python.org रिलीज़ के लिए विकल्प A का उपयोग करें। |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->