# AGENTS.md

## प्रकल्पाचा आढावा

या रिपॉझिटरीमध्ये Generative AI ची मूलतत्त्वे आणि अनुप्रयोग विकास शिकवणारा २१ धड्यांचा सर्वसमावेशक अभ्यासक्रम आहे. हा अभ्यासक्रम नवशिक्यांसाठी तयार केला असून मूलभूत संकल्पनांपासून उत्पादनासाठी सज्ज अनुप्रयोग तयार करण्यापर्यंतचे सर्व विषय यात समाविष्ट आहेत.

**मुख्य तंत्रज्ञान:**
- Python 3.12+ (Python 3.14.11 ची शिफारस केली जाते) लायब्ररींसह: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js आणि लायब्ररींसह JavaScript: `openai` (Azure OpenAI आणि Microsoft Foundry Models, दोन्ही `/openai/v1/` एंडपॉइंटद्वारे)
- बीटा `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 2026-08-26 रोजी बंद करण्यात आले; ते वापरू नका - त्याऐवजी वापरा `openai` Foundry एंडपॉइंटसाठीचे SDK `/openai/v1/` एंडपॉइंटऐवजी
- Azure OpenAI Service, OpenAI API आणि Microsoft Foundry Models (GitHub Models जुलै 2026 च्या अखेरीस बंद करण्यात आले)
- परस्परसंवादी शिक्षणासाठी Jupyter Notebooks
- एकसमान विकास वातावरणासाठी Dev Containers

**रिपॉजिटरीची रचना:**
- क्रमांकित २१ धड्यांच्या डिरेक्टरी (00-21) यांमध्ये README, कोडची उदाहरणे आणि असाइनमेंट्स आहेत
- अनेक अंमलबजावण्या: Python, TypeScript आणि कधीकधी .NET ची उदाहरणे
- ४० हून अधिक भाषांतील आवृत्त्यांची Translations डिरेक्टरी
- याद्वारे केंद्रीकृत कॉन्फिगरेशन `.env` फाइल (वापरा `.env.copy` टेम्पलेट म्हणून)

## सेटअप कमांड्स

### रिपॉजिटरीचा प्रारंभिक सेटअप

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python वातावरणाचा सेटअप

नवीन वातावरणांसाठी Python 3.14.11 वापरा. Python 3.12 ही किमान समर्थित आवृत्ती आहे.
स्वतःची requirements फाइल असलेल्या धड्यांसाठी स्वतंत्र वातावरण तयार करा.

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

### Dev Container सेटअप (शिफारस केलेले)

रिपॉजिटरीमध्ये `.devcontainer` GitHub Codespaces किंवा VS Code Dev Containers साठी कॉन्फिगरेशन समाविष्ट आहे:

1. GitHub Codespaces मध्ये किंवा Dev Containers एक्स्टेंशनसह VS Code मध्ये रिपॉजिटरी उघडा
2. Dev Container आपोआप पुढील गोष्टी करेल:
   - येथून Python अवलंबित्वे स्थापित करा `requirements.txt`
   - तयार झाल्यानंतरची स्क्रिप्ट चालवा (`.devcontainer/post-create.sh`)
   - Jupyter कर्नल सेट करा

## विकास कार्यप्रवाह

### पर्यावरण चल

API प्रवेशाची आवश्यकता असलेले सर्व धडे येथे परिभाषित पर्यावरण चल वापरतात `.env`:

- `OPENAI_API_KEY` - OpenAI API साठी
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry मधील Azure OpenAI साठी (Azure OpenAI Service आता Microsoft Foundry चा भाग आहे: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI एंडपॉइंट URL (Foundry संसाधन एंडपॉइंट)
- `AZURE_OPENAI_DEPLOYMENT` - चॅट पूर्णता मॉडेल डिप्लॉयमेंटचे नाव (कोर्सचे डीफॉल्ट: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - एम्बेडिंग्ज मॉडेल डिप्लॉयमेंटचे नाव (कोर्सचे डीफॉल्ट: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API आवृत्ती (डीफॉल्ट: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face मॉडेल्ससाठी
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry संसाधनाचा बेस URL (उदा. `https://<resource-name>.services.ai.azure.com`, प्रत्यय नाही `/models` प्रत्यय) बहु-प्रदाता मॉडेल कॅटलॉगसाठी; नमुने जोडतात `/openai/v1/` आणि वापरतात `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API की (निवृत्त झालेल्या `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - तर्क-विचार न करणारे मॉडेल (उदा. `Llama-3.3-70B-Instruct`) यांनी वापरलेले `temperature` उदाहरणे, कारण तर्क-विचार करणारी मॉडेल्स सॅम्पलिंग नियंत्रणांना समर्थन देत नाहीत

### मॉडेल वापरण्याच्या पद्धती (महत्त्वाचे)

- **डीफॉल्ट chat मॉडेल आहे `gpt-5-mini`** - सध्याचे, वापरातून वगळलेले नसलेले **reasoning** मॉडेल. २०२६ नुसार, तापमान नियंत्रणाला समर्थन देणारी जुनी "mini" मॉडेल्स (`gpt-4o-mini`, `gpt-4.1-mini`) आहेत *वापरातून वगळली जात*, म्हणून अभ्यासक्रमात GPT-5 कुटुंब प्रमाणित केले आहे.
- **Reasoning मॉडेल्स नाकारतात `temperature` आणि `top_p`**, आणि वापरतात `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) ऐवजी `max_tokens`. नमुन्यांमध्ये **जोडू** नका `temperature`/`top_p`/`max_tokens` जे कॉल करतात `gpt-5-mini`.
- **दाखवण्यासाठी `temperature`**, नमुने वापरतात **Llama** मॉडेल (`Llama-3.3-70B-Instruct`) Microsoft Foundry Models एंडपॉइंटद्वारे (`AZURE_INFERENCE_CHAT_MODEL`). sampling controls ऐवजी prompt engineering आणि reasoning controls वापरून reasoning मॉडेल्सना दिशा द्या.
- **Fine-tuning (धडा १८)** वापरतो `gpt-4.1-mini`: GPT-5 फक्त reinforcement fine-tuning ला समर्थन देते (RFT), supervised fine-tuning ला नाही (SFT) जे तिथे दाखवले आहे.
- धडे २० (Mistral) आणि २१ (Meta) वापरतात `temperature`/`max_tokens` कारण ते Mistral/Llama मॉडेल्सना उद्देशून आहेत, ज्यांना त्यांचे समर्थन आहे.

### Python उदाहरणे चालवणे

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript उदाहरणे चालवणे

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebooks चालवणे

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### वेगवेगळ्या प्रकारच्या धड्यांसह काम करणे

- **"Learn" धडे**: README.md दस्तऐवजीकरण आणि संकल्पनांवर लक्ष केंद्रित करा
- **"Build" धडे**: Python आणि TypeScript मधील कार्यरत कोड उदाहरणे समाविष्ट करा
- प्रत्येक धड्याच्या README.md मध्ये सिद्धांत, कोडची माहिती आणि व्हिडिओंचे दुवे असतात

## कोड शैली मार्गदर्शक तत्त्वे

### Python

- वापरा `python-dotenv` पर्यावरण चलांचे व्यवस्थापन करण्यासाठी
- आयात करा `openai` API परस्परसंवादांसाठी लायब्ररी
- वापरा `pylint` लिंटिंगसाठी (काही उदाहरणांमध्ये समाविष्ट आहे `# pylint: disable=all` सोपेपणासाठी)
- PEP 8 नामकरण पद्धतींचे पालन करा
- API क्रेडेन्शियल्स येथे ठेवा `.env` फाइलमध्ये; कोडमध्ये कधीही ठेवू नका

### TypeScript

- वापरा `dotenv` पर्यावरणीय चलांसाठीचे पॅकेज
- TypeScript कॉन्फिगरेशन `tsconfig.json` प्रत्येक अॅपसाठी
- वापरा `openai` Azure OpenAI आणि Microsoft Foundry Models या दोन्हींसाठीचे पॅकेज (क्लायंटला `/openai/v1/` एंडपॉइंटकडे निर्देशित करा)). कॉल करा `client.responses.create` OpenAI मॉडेलसाठी, जसे की `gpt-5-mini`; वापरा `client.chat.completions.create` non-OpenAI मॉडेलसाठी (उदा. Llama, Mistral) आणि `temperature` डेमोसाठी
- वापरा `nodemon` auto-reload सह विकासासाठी
- चालवण्यापूर्वी बिल्ड करा: `npm run build` नंतर `npm start`

### सामान्य पद्धती

- कोडची उदाहरणे सोपी आणि शैक्षणिक ठेवा
- महत्त्वाच्या संकल्पना स्पष्ट करणाऱ्या टिप्पण्या समाविष्ट करा
- प्रत्येक धड्याचा कोड स्वतंत्र आणि चालवण्यायोग्य असावा
- सुसंगत नामकरण वापरा: `aoai-` Azure OpenAI साठी उपसर्ग, `oai-` OpenAI API साठी, `githubmodels-` Microsoft Foundry Models साठी (GitHub Models काळापासूनचा जुना उपसर्ग कायम ठेवला आहे)

## दस्तऐवजीकरण मार्गदर्शक तत्त्वे

### Markdown शैली

- वर्णनात्मक Markdown लिंक वापरा; लिंकचा मजकूर चौकोनी कंसात आणि URL गोल कंसात लिहा
- सापेक्ष लिंकची सुरुवात `./` किंवा `../`
- Microsoft डोमेनवरील सर्व लिंक्समध्ये ट्रॅकिंग ID असणे आवश्यक आहे: `?WT.mc_id=academic-105485-koreyst`
- तयार केलेल्या `translations/` डिरेक्टरीतील लिंक्सना ट्रॅकिंग ID ची गरज नाही; त्यांच्या लक्ष्य फाइल्स तरीही अस्तित्वात असल्या पाहिजेत
- URL मध्ये देश-विशिष्ट लोकेल नसावेत (टाळा `/en-us/`)
- प्रतिमा `./images` फोल्डरमध्ये वर्णनात्मक नावांसह संग्रहित करा
- फाइलच्या नावांमध्ये इंग्रजी अक्षरे, अंक आणि डॅश वापरा

### भाषांतर समर्थन

- स्वयंचलित GitHub Actions द्वारे रिपॉजिटरीमध्ये ४० हून अधिक भाषांना समर्थन आहे
- भाषांतरे येथे साठवली आहेत `translations/` डिरेक्टरीमध्ये
- अपूर्ण भाषांतरे सबमिट करू नका
- मशीन भाषांतरे स्वीकारली जात नाहीत
- भाषांतरित प्रतिमा येथे साठवल्या आहेत `translated_images/` डिरेक्टरीमध्ये

## चाचणी आणि प्रमाणीकरण

### सबमिशनपूर्व तपासण्या

ही रिपॉजिटरी प्रमाणीकरणासाठी GitHub Actions वापरते. PR सबमिट करण्यापूर्वी:

1. **Markdown दुवे तपासा**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **स्वहस्ते चाचणी**:
   - Python उदाहरणे तपासा: venv सक्रिय करा आणि स्क्रिप्ट चालवा
   - TypeScript उदाहरणे तपासा: `npm install`, `npm run build`, `npm start`
   - पर्यावरण चल योग्यरीत्या कॉन्फिगर केले आहेत याची खात्री करा
   - कोडच्या उदाहरणांसह API की कार्यरत आहेत याची खात्री करा

3. **कोडची उदाहरणे**:
   - सर्व कोड त्रुटींशिवाय चालतो याची खात्री करा
   - लागू असल्यास Azure OpenAI आणि OpenAI API या दोहोंवर चाचणी करा
   - समर्थित ठिकाणी Microsoft Foundry Models सह उदाहरणे चालतात याची खात्री करा

### स्वयंचलित चाचण्या

रिपॉझिटरीच्या रूटमधून सामायिक युटिलिटी चाचण्या आणि वैज्ञानिक नमुन्यांच्या रिग्रेशन तपासण्या चालवा:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

वैज्ञानिक तपासण्या नोटबुकमधील कोड वास्तविक संख्यात्मक लायब्ररी आणि कृत्रिम
प्रदात्याच्या प्रतिसादांसह चालवतात. त्या लाइव्ह मॉडेलची उपलब्धता, क्रेडेन्शियल्स किंवा
सेवेचे वर्तन पडताळत नाहीत. लाइव्ह-प्रदाता तपासण्या वेगळ्या ठेवा आणि त्यांची गुपिते कधीही कमिट करू नका.

## Pull Request मार्गदर्शक तत्त्वे

### सबमिट करण्यापूर्वी

1. लागू असल्यास Python आणि TypeScript या दोन्हींमध्ये कोडमधील बदल तपासा
2. Markdown प्रमाणीकरण चालवा (PR वर आपोआप सुरू होते)
3. सर्व Microsoft URL मध्ये ट्रॅकिंग ID आहेत याची खात्री करा
4. सापेक्ष दुवे वैध आहेत याची तपासणी करा
5. प्रतिमांचे संदर्भ योग्यरीत्या दिले आहेत याची खात्री करा

### PR शीर्षकाचे स्वरूप

- वर्णनात्मक शीर्षके वापरा: `[Lesson 06] Fix Python example typo` किंवा `Update README for lesson 08`
- लागू असल्यास इश्यू क्रमांकाचा संदर्भ द्या: `Fixes #123`

### PR चे वर्णन

- काय आणि का बदलले हे स्पष्ट करा
- संबंधित इश्यूचे दुवे द्या
- कोडमधील बदलांसाठी कोणती उदाहरणे तपासली ते नमूद करा
- भाषांतर PR साठी, संपूर्ण भाषांतरातील सर्व फाइल्स समाविष्ट करा

### योगदानासाठीच्या आवश्यकता

- Microsoft CLA वर स्वाक्षरी करा (पहिल्या PR वेळी आपोआप)
- बदल करण्यापूर्वी रिपॉजिटरी तुमच्या खात्यात फोर्क करा
- प्रत्येक तार्किक बदलासाठी एक PR (असंबंधित दुरुस्त्या एकत्र करू नका)
- शक्य असल्यास PR केंद्रित आणि लहान ठेवा

## सामान्य कार्यप्रवाह

### नवीन कोडचे उदाहरण जोडणे

1. योग्य धड्याच्या डिरेक्टरीमध्ये जा
2. येथे उदाहरण तयार करा `python/` किंवा `typescript/` सबडिरेक्टरीमध्ये
3. नामकरण पद्धतीचे पालन करा: `{provider}-{example-name}.{py|ts|js}`
4. प्रत्यक्ष API क्रेडेन्शियल्ससह चाचणी करा
5. नवीन पर्यावरण चलांची नोंद धड्याच्या README मध्ये करा

### दस्तऐवजीकरण अद्ययावत करणे

1. धड्याच्या डिरेक्टरीतील README.md संपादित करा
2. Markdown मार्गदर्शक तत्त्वांचे पालन करा (ट्रॅकिंग ID, सापेक्ष दुवे)
3. भाषांतरे अद्ययावत करण्याचे काम GitHub Actions द्वारे केले जाते (स्वहस्ते संपादित करू नका)
4. सर्व दुवे वैध आहेत याची चाचणी करा

### Dev Containers सह काम करणे

1. रेपॉझिटरीमध्ये समाविष्ट आहे `.devcontainer/devcontainer.json`
2. पोस्ट-क्रिएट स्क्रिप्ट Python अवलंबित्वे आपोआप स्थापित करते
3. Python आणि Jupyter साठीचे विस्तार पूर्व-कॉन्फिगर केलेले आहेत
4. पर्यावरण यावर आधारित आहे `mcr.microsoft.com/devcontainers/universal:2.13`, ज्यामध्ये Python feature ने Python 3.14.11 आवृत्ती निवडली आहे

## डिप्लॉयमेंट आणि प्रकाशन

ही शिकण्यासाठीची रिपॉजिटरी आहे - येथे डिप्लॉयमेंट प्रक्रिया नाही. अभ्यासक्रमाचा वापर पुढील ठिकाणी केला जातो:

1. **GitHub रिपॉजिटरी**: कोड आणि दस्तऐवजीकरणाचा थेट प्रवेश
2. **GitHub Codespaces**: आधीच कॉन्फिगर केलेल्या सेटअपसह त्वरित विकास वातावरण
3. **Microsoft Learn**: मजकूर अधिकृत शिक्षण प्लॅटफॉर्मवर पुनर्प्रकाशित केला जाऊ शकतो
4. **docsify**: Markdown मधून तयार केलेली दस्तऐवजीकरण साइट (पहा `docsifytopdf.js` आणि `package.json`)

### दस्तऐवजीकरण साइट बिल्ड करणे

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## समस्या निवारण

### सामान्य समस्या

**Python इम्पोर्ट त्रुटी**:
- आभासी वातावरण सक्रिय असल्याची खात्री करा
- चालवा `pip install -r requirements.txt`
- Python आवृत्ती 3.12 किंवा त्यानंतरची आहे का ते तपासा (3.14.11 ची शिफारस केली जाते)

**TypeScript बिल्ड त्रुटी**:
- चालवा `npm install` विशिष्ट अॅपच्या डिरेक्टरीमध्ये
- Node.js ची आवृत्ती सुसंगत आहे याची खात्री करा
- साफ करा `node_modules` आणि गरज असल्यास पुन्हा स्थापित करा

**API प्रमाणीकरण त्रुटी**:
- तपासा `.env` फाइल अस्तित्वात आहे आणि त्यातील मूल्ये योग्य आहेत
- API की वैध आणि कालबाह्य नसल्याची खात्री करा
- तुमच्या प्रदेशासाठी एंडपॉइंट URL योग्य आहेत याची खात्री करा

**पर्यावरण चल उपलब्ध नाहीत**:
- कॉपी करा `.env.copy` येथे `.env`
- तुम्ही ज्या धड्यावर काम करत आहात त्यासाठीची सर्व आवश्यक मूल्ये भरा
- अपडेट केल्यानंतर तुमचा अनुप्रयोग पुन्हा सुरू करा `.env`

## अतिरिक्त संसाधने

- [अभ्यासक्रम सेटअप मार्गदर्शिका](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [योगदान मार्गदर्शक तत्त्वे](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [आचारसंहिता](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [सुरक्षा धोरण](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [प्रगत कोड नमुन्यांचा संग्रह](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## प्रकल्प-विशिष्ट नोंदी

- हा एक **शैक्षणिक रिपॉजिटरी** आहे; उत्पादनासाठीचा कोड नव्हे, तर शिकण्यावर केंद्रित
- संकल्पना शिकवण्यावर लक्ष केंद्रित करण्यासाठी उदाहरणे हेतुपुरस्सर सोपी ठेवली आहेत
- कोडची गुणवत्ता आणि शिकण्यासाठीची स्पष्टता यांचा समतोल राखला आहे
- प्रत्येक धडा स्वतंत्र आहे आणि तो वेगळा पूर्ण करता येतो
- रिपॉजिटरीमध्ये अनेक API प्रदात्यांना समर्थन आहे: Azure OpenAI, OpenAI, Microsoft Foundry Models आणि Foundry Local व Ollama सारखे ऑफलाइन प्रदाते
- स्वयंचलित भाषांतर कार्यप्रवाहांद्वारे मजकूर अनेक भाषांमध्ये उपलब्ध आहे
- प्रश्न आणि मदतीसाठी Discord वर सक्रिय समुदाय

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->