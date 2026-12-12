# स्थानीय सेटअप 🖥️

**अगर आप सब कुछ अपने लैपटॉप पर चलाना पसंद करते हैं, तो इस गाइड का उपयोग करें.**   
आपके पास दो विकल्प हैं: **(A) नेटिव Python + वर्चुअल एन्वायरनमेंट** या **(B) Docker के साथ VS Code Dev Container**.  
जो विकल्प आपको आसान लगे, उसे चुनें—दोनों से आपको वही पाठ मिलेंगे।

## 1. पूर्वापेक्षाएँ

| टूल               | संस्करण / टिप्पणियाँ                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) अनुशंसित; न्यूनतम Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) पाठ 6–9 और 11 के TypeScript नमूनों के लिए |
| **Git**            | नवीनतम (Xcode के साथ आता है / Windows के लिए Git / Linux पैकेज मैनेजर)                   |
| **VS Code**        | वैकल्पिक, लेकिन अनुशंसित <https://code.visualstudio.com>                             |
| **Docker Desktop** | *केवल* विकल्प B के लिए। मुफ़्त इंस्टॉलेशन: <https://docs.docker.com/desktop/>                |

> 💡 **सुझाव** – टर्मिनल में टूल सत्यापित करें:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript नमूनों के लिए, निर्भरताएँ इंस्टॉल करने से पहले `node --version` जाँचें। प्रत्येक नमूना डायरेक्टरी में यह चलाएँ `npm ci`, `npm run build`, और `npm start`। शामिल TypeScript 5 कंपाइलर को बनाए रखें: नमूनों में `ts-node`का उपयोग होता है, जिसके लिए ऐसे कंपाइलर API की आवश्यकता होती है जो TypeScript 7 में उपलब्ध नहीं है।

Python 3.14 के लिए Python प्रोजेक्ट से बग और सुरक्षा संबंधी सुधार मिलते हैं। Python
3.12 और 3.13 को सुरक्षा सुधारों के लिए समर्थन मिलता रहेगा, लेकिन नए एन्वायरनमेंट के लिए ये अनुशंसित
शुरुआती विकल्प नहीं हैं। इंटरप्रेटर चुनते समय [Python संस्करण की स्थिति](https://devguide.python.org/versions/)
देखें।

यह मानकर चलने के बजाय कि Python का हर नया रिलीज़
हर पाठ के लिए पैकेज उपलब्ध कराएगा, अनुशंसित संस्करण से शुरुआत करें। विशेष रूप से, पाठ 20 में उपयोग की गई FAISS लाइब्रेरी
के लिए आपके Python संस्करण और ऑपरेटिंग सिस्टम के अनुकूल बिल्ड आवश्यक है।

## 2. विकल्प A – नेटिव Python (सबसे तेज़)

### चरण 1 इस रिपॉज़िटरी को क्लोन करें

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### चरण 2 वर्चुअल एन्वायरनमेंट बनाएँ और सक्रिय करें

सबसे पहले, चलाएँ `python --version` यह जाँचने के लिए कि आपका टर्मिनल कौन-सा इंटरप्रेटर उपयोग कर रहा है।
अगर आप किसी मौजूदा एन्वायरनमेंट को अपग्रेड कर रहे हैं, तो पुराने एन्वायरनमेंट की कॉपी बनाने के बजाय नए
Python इंस्टॉलेशन से एक नया एन्वायरनमेंट बनाएँ। वर्चुअल एन्वायरनमेंट
इस कोर्स के पैकेजों को अन्य प्रोजेक्ट से अलग रखता है।

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ प्रॉम्प्ट अब इससे शुरू होना चाहिए (.venv)—इसका मतलब है कि आप एन्वायरनमेंट के अंदर हैं।

### चरण 3 निर्भरताएँ इंस्टॉल करें

```bash
python -m pip install -r requirements.txt
python -m pip check
```

अगर किसी पाठ की अपनी `requirements.txt`फ़ाइल है, तो उस पाठ के लिए एक अलग वर्चुअल एन्वायरनमेंट बनाएँ
और उसकी जगह वही फ़ाइल इंस्टॉल करें। इससे उसके SDK संस्करण एक साथ और संगत रहते हैं;
उदाहरण के लिए, पाठ 17 में अलग से पिन किया गया Agent Framework स्टैक उपयोग होता है।

API कुंजियों [पर खंड 3 पर जाएँ](#3-add-your-api-keys)

## 2. विकल्प B – VS Code Dev Container (Docker)

हमने इस रिपॉज़िटरी और कोर्स को [डेवलपमेंट कंटेनर](https://containers.dev?WT.mc_id=academic-105485-koreyst) के साथ सेट अप किया है, जो Universal इमेज के .NET, Node.js और Java टूल रखता है और Python 3.14.11 चुनता है। कॉन्फ़िगरेशन यहाँ है `.devcontainer/devcontainer.json`। नोटबुक खोलते समय, **Python (GenAI course)** कर्नेल चुनें।

>**इसे क्यों चुनें?**
>Codespaces जैसा ही एन्वायरनमेंट; निर्भरताओं में कोई बदलाव नहीं।

### चरण 0 अतिरिक्त चीज़ें इंस्टॉल करें

Docker Desktop – पुष्टि करें कि ```docker --version``` काम करता है।
VS Code Remote – Containers एक्सटेंशन (ID: ms-vscode-remote.remote-containers).

### चरण 1 VS Code में रिपॉज़िटरी खोलें

File ▸ Open Folder… → generative-ai-for-beginners

VS Code .devcontainer को पहचानता है/ और एक प्रॉम्प्ट दिखाता है।

### चरण 2 कंटेनर में फिर से खोलें

“Reopen in Container” पर क्लिक करें। पहले बिल्ड में Python और कोर्स पैकेज इंस्टॉल होने के दौरान कई मिनट लग सकते हैं।
टर्मिनल प्रॉम्प्ट दिखने पर, आप कंटेनर के अंदर होंगे।

## 2. विकल्प C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) इंस्टॉल करने के लिए एक हल्का इंस्टॉलर है [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)और Python, साथ ही कुछ पैकेज भी।
Conda स्वयं एक पैकेज मैनेजर है, जो अलग-अलग Python [**वर्चुअल एन्वायरनमेंट**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) और पैकेजों के बीच सेटअप करना और स्विच करना आसान बनाता है। यह उन पैकेजों को इंस्टॉल करने में भी उपयोगी है जो उपलब्ध नहीं हैं `pip`.

### चरण 0 Miniconda इंस्टॉल करें

इसे सेट अप करने के लिए [MiniConda इंस्टॉलेशन गाइड](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) का पालन करें।

```bash
conda --version
```

### चरण 1 वर्चुअल एन्वायरनमेंट बनाएँ

रिपॉज़िटरी के रूट से दी गई `.devcontainer/environment.yml` फ़ाइल का उपयोग करें।

### चरण 2 अपनी एन्वायरनमेंट फ़ाइल भरें

यह फ़ाइल Conda के `defaults`
चैनल में उपलब्ध Python 3.14 का नवीनतम पैच चुनती है। Conda पैकेज, Python.org रिलीज़ के बाद उपलब्ध हो सकते हैं; अगर आपको तुरंत Python 3.14.11 का सटीक इंटरप्रेटर चाहिए, तो विकल्प A का उपयोग करें।
दिए गए निर्देशों का पालन करें।

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### चरण 3 अपना Conda एन्वायरनमेंट बनाएँ

नीचे दिए गए कमांड अपनी कमांड लाइन/टर्मिनल

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

में चलाएँ। [Conda एन्वायरनमेंट गाइड](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) देखें, अगर आपको कोई समस्या आती है।

## 2. विकल्प D – क्लासिक Jupyter / Jupyter Lab (अपने ब्राउज़र में)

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

इससे Jupyter इंस्टेंस शुरू होगा और इसे ऐक्सेस करने का URL कमांड लाइन विंडो में दिखाई देगा।

URL पर जाने के बाद, आपको कोर्स की रूपरेखा दिखनी चाहिए और आप किसी भी `*.ipynb` फ़ाइल पर जा सकेंगे। उदाहरण के लिए, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. अपनी API कुंजियाँ जोड़ें

किसी भी प्रकार का एप्लिकेशन बनाते समय अपनी API कुंजियों को सुरक्षित रखना महत्वपूर्ण है। हमारा सुझाव है कि API कुंजियों को सीधे अपने कोड में न रखें। इन विवरणों को किसी सार्वजनिक रिपॉज़िटरी में कमिट करने से सुरक्षा संबंधी समस्याएँ हो सकती हैं और किसी हमलावर द्वारा उनका उपयोग किए जाने पर अनचाहे खर्च भी हो सकते हैं।
यहाँ Microsoft Foundry Models के क्रेडेंशियल के लिए Python की `.env` फ़ाइल बनाने और उसमें क्रेडेंशियल जोड़ने की चरण-दर-चरण गाइड है:

> **ध्यान दें:** इस गाइड में [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [का उपयोग किया गया है। पाठ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) में वही न्यूनतम Python संस्करण और मॉडल API कुंजियों के बजाय Microsoft Entra ID प्रमाणीकरण का उपयोग होता है; उस पाठ के स्थानीय सेटअप का पालन करें। पूरी तरह ऑफ़लाइन काम करना चाहते हैं? देखें [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **अपने प्रोजेक्ट की डायरेक्टरी पर जाएँ**: अपना टर्मिनल या कमांड प्रॉम्प्ट खोलें और अपने प्रोजेक्ट की उस रूट डायरेक्टरी पर जाएँ जहाँ आप `.env` फ़ाइल बनाना चाहते हैं।

   ```bash
   cd path/to/your/project
   ```

2. **फ़ाइल बनाएँ `.env` फ़ाइल**: अपना पसंदीदा टेक्स्ट एडिटर इस्तेमाल करके `.env`नाम की एक नई फ़ाइल बनाएँ। अगर आप कमांड लाइन का उपयोग कर रहे हैं, तो आप `touch` (Unix-आधारित सिस्टम पर) या `echo` (Windows पर):

   का उपयोग कर सकते हैं:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **फ़ाइल संपादित करें `.env` फ़ाइल**: खोलें `.env` फ़ाइल को टेक्स्ट एडिटर में (जैसे VS Code, Notepad++ या किसी अन्य एडिटर में)खोलें। फ़ाइल में नीचे दी गई पंक्तियाँ जोड़ें और प्लेसहोल्डर की जगह अपने Microsoft Foundry प्रोजेक्ट का वास्तविक एंडपॉइंट और API कुंजी डालें:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **फ़ाइल सहेजें**: बदलाव सहेजें और टेक्स्ट एडिटर बंद करें।

5. **इंस्टॉल करें `python-dotenv`**: अगर आपने अभी तक इंस्टॉल नहीं किया है, तो आपको `python-dotenv` पैकेज इंस्टॉल करना होगा, ताकि एन्वायरनमेंट वेरिएबल को `.env` फ़ाइल से अपने Python एप्लिकेशन में लोड किया जा सके। इसे इस तरह इंस्टॉल किया जा सकता है `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **अपने Python स्क्रिप्ट में एन्वायरनमेंट वेरिएबल लोड करें**: अपने Python स्क्रिप्ट में, `python-dotenv` पैकेज का उपयोग करके एन्वायरनमेंट वेरिएबल को `.env` फ़ाइल से लोड करें:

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

बस, हो गया! आपने सफलतापूर्वक `.env` फ़ाइल बनाई, उसमें Microsoft Foundry Models के क्रेडेंशियल जोड़े और उन्हें अपने Python एप्लिकेशन में लोड किया।

🔐 .env को कभी कमिट न करें—यह पहले से .gitignore में है।
प्रोवाइडर के पूरे निर्देश यहाँ हैं [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. आगे क्या?

| मैं चाहता/चाहती हूँ कि…          | यहाँ जाएँ…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| पाठ 1 शुरू करें      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM प्रोवाइडर सेट अप करें | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| अन्य शिक्षार्थियों से मिलें | [हमारे Discord से जुड़ें](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. समस्या निवारण

| समस्या का लक्षण                                   | समाधान                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python को PATH में जोड़ें या इंस्टॉल करने के बाद टर्मिनल फिर से खोलें            |
| `pip` व्हील्स बिल्ड नहीं हो पा रहे (Windows)       | `pip install --upgrade pip setuptools wheel` फिर से कोशिश करें।        |
| `ModuleNotFoundError: dotenv`             | चलाएँ `pip install -r requirements.txt` (एन्वायरनमेंट इंस्टॉल नहीं हुआ).   |
| Docker बिल्ड विफल हो रहा है *जगह खाली नहीं है*        | Docker Desktop ▸ *Settings* ▸ *Resources* → डिस्क का आकार बढ़ाएँ। |
| VS Code बार-बार फिर से खोलने का प्रॉम्प्ट दिखाता है         | हो सकता है कि आपके पास दोनों विकल्प सक्रिय हों; इनमें से एक चुनें (venv **या** कंटेनर)|
| OpenAI 401 / 429 त्रुटियाँ                   | जाँचें `OPENAI_API_KEY` मान / अनुरोध दर की सीमाएँ।             |
| Conda को अनुरोधित Python संस्करण नहीं मिल रहा    | चुने गए चैनल के उपलब्ध संस्करण जाँचें, या Python.org रिलीज़ के लिए विकल्प A का उपयोग करें। |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->