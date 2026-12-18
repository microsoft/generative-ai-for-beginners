# AGENTS.md

## परियोजना का परिचय

इस रिपॉज़िटरी में जनरेटिव AI की बुनियादी अवधारणाओं और एप्लिकेशन विकास को सिखाने वाला 21 पाठों का एक व्यापक पाठ्यक्रम है। यह पाठ्यक्रम शुरुआती लोगों के लिए बनाया गया है और इसमें बुनियादी अवधारणाओं से लेकर प्रोडक्शन के लिए तैयार एप्लिकेशन बनाने तक सब कुछ शामिल है।

**प्रमुख तकनीकें:**
- Python 3.12+ (Python 3.14.11 अनुशंसित) लाइब्रेरी सहित: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js और लाइब्रेरी सहित JavaScript: `openai` (Azure OpenAI और Microsoft Foundry Models, दोनों इस माध्यम से `/openai/v1/` एंडपॉइंट)
- बीटा `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK को 2026-08-26 को बंद कर दिया गया था; इसका उपयोग न करें—इसके बजाय `openai` Foundry एंडपॉइंट के विरुद्ध SDK का उपयोग करें `/openai/v1/` के बजाय
- Azure OpenAI Service, OpenAI API, और Microsoft Foundry Models (GitHub Models को जुलाई 2026 के अंत में बंद कर दिया गया था)
- इंटरैक्टिव लर्निंग के लिए Jupyter Notebooks
- एकसमान विकास परिवेश के लिए Dev Containers

**रिपॉज़िटरी की संरचना:**
- क्रमांकित 21 पाठ निर्देशिकाएँ (00-21) जिनमें README, कोड उदाहरण और असाइनमेंट हैं
- एकाधिक कार्यान्वयन: Python, TypeScript और कभी-कभी .NET उदाहरण
- 40 से अधिक भाषा संस्करणों वाली अनुवाद निर्देशिका
- इसके माध्यम से केंद्रीकृत कॉन्फ़िगरेशन: `.env` फ़ाइल (टेम्पलेट के रूप में `.env.copy` का उपयोग करें)

## सेटअप कमांड

### प्रारंभिक रिपॉज़िटरी सेटअप

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python वातावरण सेटअप

नए एनवायरनमेंट के लिए Python 3.14.11 का उपयोग करें। Python 3.12 न्यूनतम समर्थित संस्करण है।
पाठों के लिए उनकी अपनी requirements फ़ाइल वाला एक अलग एनवायरनमेंट बनाएँ।

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/TypeScript सेटअप

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container सेटअप (अनुशंसित)

रिपॉज़िटरी में एक `.devcontainer` कॉन्फ़िगरेशन है, जो GitHub Codespaces या VS Code Dev Containers के लिए है:

1. रिपॉज़िटरी को GitHub Codespaces या Dev Containers एक्सटेंशन वाले VS Code में खोलें
2. Dev Container स्वचालित रूप से:
   - इससे Python निर्भरताएँ इंस्टॉल करेगा: `requirements.txt`
   - निर्माण के बाद की स्क्रिप्ट चलाएगा (`.devcontainer/post-create.sh`)
   - Jupyter कर्नेल सेट अप करेगा

## विकास कार्यप्रवाह

### पर्यावरण चर

API एक्सेस की आवश्यकता वाले सभी पाठ इसमें परिभाषित पर्यावरण चरों का उपयोग करते हैं: `.env`:

- `OPENAI_API_KEY` - OpenAI API के लिए
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry में Azure OpenAI के लिए (Azure OpenAI Service अब Microsoft Foundry का हिस्सा है: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI एंडपॉइंट URL (Foundry संसाधन एंडपॉइंट)
- `AZURE_OPENAI_DEPLOYMENT` - चैट कंप्लीशन मॉडल डिप्लॉयमेंट का नाम (कोर्स का डिफ़ॉल्ट: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - एम्बेडिंग मॉडल डिप्लॉयमेंट का नाम (कोर्स का डिफ़ॉल्ट: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API संस्करण (डिफ़ॉल्ट: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face मॉडल के लिए
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry संसाधन का बेस URL (उदाहरण के लिए `https://<resource-name>.services.ai.azure.com`, बिना `/models` suffix) बहु-प्रदाता मॉडल कैटलॉग के लिए; नमूने जोड़ते हैं `/openai/v1/` और उपयोग करते हैं `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API कुंजी (सेवानिवृत्त हो चुके `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - एक गैर-रीज़निंग मॉडल (उदाहरण के लिए `Llama-3.3-70B-Instruct`) द्वारा उपयोग किया गया `temperature` उदाहरणों में, क्योंकि रीज़निंग मॉडल सैंपलिंग नियंत्रणों का समर्थन नहीं करते

### मॉडल संबंधी परंपराएँ (महत्वपूर्ण)

- **डिफ़ॉल्ट चैट मॉडल है `gpt-5-mini`** - एक वर्तमान, अप्रचलित न हुआ **रीजनिंग** मॉडल। 2026 तक तापमान नियंत्रित करने में सक्षम पुराने "mini" मॉडल (`gpt-4o-mini`, `gpt-4.1-mini`) को *अप्रचलित किया जा रहा है*, इसलिए पाठ्यक्रम में GPT-5 परिवार को मानक बनाया गया है।
- **रीजनिंग मॉडल इनको अस्वीकार करते हैं: `temperature` और `top_p`**, और `max_output_tokens` (Responses API) / `max_completion_tokens` (चैट कंप्लीशन) में इसके बजाय `max_tokens`का उपयोग करते हैं। **न** करें: `temperature`/`top_p`/`max_tokens` उन नमूनों में जोड़ना जो इसे कॉल करते हैं: `gpt-5-mini`.
- **इसे प्रदर्शित करने के लिए: `temperature`**, नमूने एक **Llama** मॉडल का (`Llama-3.3-70B-Instruct`) Microsoft Foundry Models एंडपॉइंट के माध्यम से उपयोग करते हैं (`AZURE_INFERENCE_CHAT_MODEL`)। रीजनिंग मॉडल को सैंपलिंग सेटिंग के बजाय प्रॉम्प्ट इंजीनियरिंग और रीजनिंग नियंत्रणों से निर्देशित करें।
- **फ़ाइन-ट्यूनिंग (पाठ 18)** में यह बरकरार है: `gpt-4.1-mini`: GPT-5 केवल रीइनफ़ोर्समेंट फ़ाइन-ट्यूनिंग (RFT)का समर्थन करता है, न कि सुपरवाइज़्ड फ़ाइन-ट्यूनिंग (SFT) का, जो वहाँ दिखाई गई है।
- पाठ 20 (Mistral) और 21 (Meta) में ये बरकरार हैं: `temperature`/`max_tokens` क्योंकि वे Mistral/Llama मॉडल को लक्षित करते हैं, जो इनका समर्थन करते हैं।

### Python उदाहरण चलाना

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript उदाहरण चलाना

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebooks चलाना

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### विभिन्न प्रकार के पाठों पर काम करना

- **"सीखें" पाठ**: README.md दस्तावेज़ और अवधारणाओं पर केंद्रित हैं
- **"बनाएँ" पाठ**: इनमें Python और TypeScript में काम करने वाले कोड उदाहरण शामिल हैं
- हर पाठ में सिद्धांत, कोड की चरणबद्ध व्याख्या और वीडियो सामग्री के लिंक वाली README.md है

## कोड शैली दिशानिर्देश

### Python

- पर्यावरण चर प्रबंधन के लिए `python-dotenv` का उपयोग करें
- API इंटरैक्शन के लिए `openai` लाइब्रेरी इम्पोर्ट करें
- लिंटिंग के लिए `pylint` का उपयोग करें (कुछ उदाहरणों में `# pylint: disable=all` सरलता के लिए शामिल है)
- PEP 8 नामकरण परंपराओं का पालन करें
- API क्रेडेंशियल इस `.env` फ़ाइल में रखें, कभी भी कोड में नहीं

### TypeScript

- उपयोग करें `dotenv` पर्यावरण चरों के लिए पैकेज
- TypeScript कॉन्फ़िगरेशन, `tsconfig.json` प्रत्येक ऐप के लिए
- इस्तेमाल करें `openai` Azure OpenAI और Microsoft Foundry Models दोनों के लिए पैकेज (क्लाइंट को `/openai/v1/` एंडपॉइंट पर निर्देशित करें)। कॉल करें `client.responses.create` OpenAI मॉडल के लिए, जैसे `gpt-5-mini`; उपयोग करें `client.chat.completions.create` गैर-OpenAI मॉडल के लिए (जैसे Llama, Mistral) और `temperature` डेमो के लिए
- उपयोग करें `nodemon` ऑटो-रीलोड के साथ विकास के लिए
- चलाने से पहले बिल्ड करें: `npm run build` फिर `npm start`

### सामान्य परंपराएँ

- कोड उदाहरण सरल और शिक्षाप्रद रखें
- मुख्य अवधारणाओं को समझाने वाली टिप्पणियाँ शामिल करें
- हर पाठ का कोड स्वतंत्र और चलाने योग्य होना चाहिए
- एकसमान नामकरण अपनाएँ: `aoai-` Azure OpenAI के लिए उपसर्ग, `oai-` OpenAI API के लिए, `githubmodels-` Microsoft Foundry Models के लिए (GitHub Models के दौर का पुराना उपसर्ग बरकरार रखा गया है)

## दस्तावेज़ीकरण दिशानिर्देश

### Markdown शैली

- वर्णनात्मक Markdown लिंक का उपयोग करें, जिनमें लिंक टेक्स्ट वर्गाकार कोष्ठकों में और URL कोष्ठकों में हो
- सापेक्ष लिंक की शुरुआत इससे होनी चाहिए `./` या `../`
- Microsoft डोमेन के सभी लिंक में यह ट्रैकिंग ID शामिल होनी चाहिए: `?WT.mc_id=academic-105485-koreyst`
- जनरेट की गई `translations/` डायरेक्टरी के लिंक में ट्रैकिंग ID की ज़रूरत नहीं है; फिर भी उनकी लक्ष्य फ़ाइलें मौजूद होनी चाहिए
- URL में देश-विशिष्ट लोकेल न रखें (बचें `/en-us/`)
- इनमें संग्रहीत छवियों के `./images` फ़ोल्डर में वर्णनात्मक नाम होने चाहिए
- फ़ाइल नामों में अंग्रेज़ी अक्षरों, अंकों और डैश का उपयोग करें

### अनुवाद समर्थन

- रिपॉज़िटरी स्वचालित GitHub Actions के माध्यम से 40 से अधिक भाषाओं का समर्थन करती है
- अनुवाद `translations/` निर्देशिका में संग्रहीत हैं
- आंशिक अनुवाद सबमिट न करें
- मशीनी अनुवाद स्वीकार नहीं किए जाते
- अनुवादित चित्र `translated_images/` निर्देशिका में संग्रहीत हैं

## परीक्षण और सत्यापन

### सबमिट करने से पहले की जाँच

यह रिपॉज़िटरी सत्यापन के लिए GitHub Actions का उपयोग करती है। PR सबमिट करने से पहले:

1. **Markdown लिंक जाँचें**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **मैन्युअल परीक्षण**:
   - Python उदाहरणों का परीक्षण करें: venv सक्रिय करें और स्क्रिप्ट चलाएँ
   - TypeScript उदाहरणों का परीक्षण करें: `npm install`, `npm run build`, `npm start`
   - सत्यापित करें कि पर्यावरण चर सही ढंग से कॉन्फ़िगर हैं
   - जाँचें कि API कुंजियाँ कोड उदाहरणों के साथ काम करती हैं

3. **कोड उदाहरण**:
   - सुनिश्चित करें कि सारा कोड बिना त्रुटि के चलता है
   - जहाँ लागू हो, Azure OpenAI और OpenAI API दोनों के साथ परीक्षण करें
   - जहाँ समर्थित हो, सत्यापित करें कि उदाहरण Microsoft Foundry Models के साथ काम करते हैं

### स्वचालित परीक्षण

रिपॉज़िटरी के रूट से साझा यूटिलिटी परीक्षण और वैज्ञानिक नमूना प्रतिगमन जाँचें चलाएँ:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

वैज्ञानिक जाँचें नोटबुक कोड को वास्तविक संख्यात्मक लाइब्रेरी और कृत्रिम
प्रदाता प्रतिक्रियाओं के साथ चलाती हैं। वे लाइव मॉडल की उपलब्धता, क्रेडेंशियल या
सेवा के व्यवहार को मान्य नहीं करतीं। लाइव-प्रदाता जाँचों को अलग रखें और उनके सीक्रेट कभी कमिट न करें।

## पुल रिक्वेस्ट दिशानिर्देश

### सबमिट करने से पहले

1. जहाँ लागू हो, Python और TypeScript दोनों में कोड परिवर्तनों का परीक्षण करें
2. Markdown सत्यापन चलाएँ (PR पर स्वचालित रूप से शुरू होता है)
3. सुनिश्चित करें कि सभी Microsoft URL पर ट्रैकिंग ID मौजूद हैं
4. जाँचें कि सापेक्ष लिंक मान्य हैं
5. सत्यापित करें कि चित्रों के संदर्भ सही हैं

### PR शीर्षक का प्रारूप

- वर्णनात्मक शीर्षक उपयोग करें: `[Lesson 06] Fix Python example typo` या `Update README for lesson 08`
- जहाँ लागू हो, इश्यू नंबर का संदर्भ दें: `Fixes #123`

### PR विवरण

- बताएँ कि क्या बदला गया और क्यों
- संबंधित इश्यू के लिंक दें
- कोड परिवर्तनों के लिए बताएँ कि किन उदाहरणों का परीक्षण किया गया
- अनुवाद PR के लिए पूर्ण अनुवाद की सभी फ़ाइलें शामिल करें

### योगदान आवश्यकताएँ

- Microsoft CLA पर हस्ताक्षर करें (पहले PR पर स्वचालित)
- परिवर्तन करने से पहले रिपॉज़िटरी को अपने खाते में फ़ोर्क करें
- हर तार्किक परिवर्तन के लिए एक PR (असंबंधित सुधारों को एक साथ न जोड़ें)
- जहाँ संभव हो, PR केंद्रित और छोटे रखें

## सामान्य कार्यप्रवाह

### नया कोड उदाहरण जोड़ना

1. उपयुक्त पाठ निर्देशिका में जाएँ
2. इस उपनिर्देशिका में उदाहरण बनाएँ: `python/` या `typescript/` उपनिर्देशिका
3. नामकरण परंपरा का पालन करें: `{provider}-{example-name}.{py|ts|js}`
4. वास्तविक API क्रेडेंशियल के साथ परीक्षण करें
5. पाठ के README में किसी भी नए पर्यावरण चर का दस्तावेज़ीकरण करें

### दस्तावेज़ीकरण अपडेट करना

1. पाठ निर्देशिका में README.md संपादित करें
2. Markdown दिशानिर्देशों का पालन करें (ट्रैकिंग ID, सापेक्ष लिंक)
3. अनुवादों के अपडेट GitHub Actions द्वारा संभाले जाते हैं (मैन्युअल रूप से संपादित न करें)
4. जाँचें कि सभी लिंक मान्य हैं

### Dev Containers के साथ काम करना

1. रिपॉज़िटरी में शामिल हैं `.devcontainer/devcontainer.json`
2. पोस्ट-क्रिएट स्क्रिप्ट Python निर्भरताएँ अपने-आप इंस्टॉल करती है
3. Python और Jupyter के एक्सटेंशन पहले से कॉन्फ़िगर किए गए हैं
4. पर्यावरण इस पर आधारित है `mcr.microsoft.com/devcontainers/universal:2.13`, जिसमें Python फ़ीचर द्वारा Python 3.14.11 चुना गया है

## डिप्लॉयमेंट और प्रकाशन

यह सीखने के लिए एक रिपॉज़िटरी है - इसकी कोई डिप्लॉयमेंट प्रक्रिया नहीं है। पाठ्यक्रम का उपयोग इन माध्यमों से होता है:

1. **GitHub रिपॉज़िटरी**: कोड और दस्तावेज़ीकरण तक सीधी पहुँच
2. **GitHub Codespaces**: पहले से कॉन्फ़िगर सेटअप वाला तत्काल विकास वातावरण
3. **Microsoft Learn**: सामग्री आधिकारिक शिक्षण प्लेटफ़ॉर्म पर भी प्रकाशित की जा सकती है
4. **docsify**: Markdown से बनाई गई दस्तावेज़ीकरण साइट (देखें `docsifytopdf.js` और `package.json`)

### दस्तावेज़ीकरण साइट बनाना

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## समस्या निवारण

### सामान्य समस्याएँ

**Python इम्पोर्ट त्रुटियाँ**:
- सुनिश्चित करें कि वर्चुअल एनवायरनमेंट सक्रिय है
- चलाएँ `pip install -r requirements.txt`
- जाँचें कि Python संस्करण 3.12 या उससे बाद का है (3.14.11 अनुशंसित)

**TypeScript बिल्ड त्रुटियाँ**:
- चलाएँ `npm install` संबंधित ऐप निर्देशिका में
- जाँचें कि Node.js संस्करण संगत है
- साफ़ करें: `node_modules` और आवश्यकता होने पर पुनः इंस्टॉल करें

**API प्रमाणीकरण त्रुटियाँ**:
- सत्यापित करें कि `.env` फ़ाइल मौजूद है और उसमें सही मान हैं
- जाँचें कि API कुंजियाँ मान्य हैं और उनकी समय-सीमा समाप्त नहीं हुई है
- सुनिश्चित करें कि एंडपॉइंट URL आपके क्षेत्र के लिए सही हैं

**गायब पर्यावरण चर**:
- कॉपी करें: `.env.copy` इसमें: `.env`
- जिस पाठ पर काम कर रहे हैं उसके लिए सभी आवश्यक मान भरें
- अपडेट करने के बाद अपना एप्लिकेशन पुनः आरंभ करें: `.env`

## अतिरिक्त संसाधन

- [पाठ्यक्रम सेटअप मार्गदर्शिका](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [योगदान संबंधी दिशानिर्देश](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [आचार संहिता](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [सुरक्षा नीति](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [उन्नत कोड नमूनों का संग्रह](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## परियोजना-विशिष्ट नोट्स

- यह एक **शैक्षिक रिपॉज़िटरी** है, जो प्रोडक्शन कोड के बजाय सीखने पर केंद्रित है
- उदाहरण जानबूझकर सरल और अवधारणाएँ सिखाने पर केंद्रित हैं
- कोड गुणवत्ता और शैक्षिक स्पष्टता के बीच संतुलन रखा जाता है
- हर पाठ स्वतंत्र है और अलग से पूरा किया जा सकता है
- रिपॉज़िटरी कई API प्रदाताओं का समर्थन करती है: Azure OpenAI, OpenAI, Microsoft Foundry Models और Foundry Local तथा Ollama जैसे ऑफ़लाइन प्रदाता
- सामग्री बहुभाषी है और अनुवाद कार्यप्रवाह स्वचालित हैं
- प्रश्नों और सहायता के लिए Discord पर सक्रिय समुदाय मौजूद है

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->