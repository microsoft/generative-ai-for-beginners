# AGENTS.md

## परियोजनाको परिचय

यो रिपोजिटरीमा Generative AI का आधारभूत कुरा र एप्लिकेसन विकास सिकाउने २१-पाठको विस्तृत पाठ्यक्रम छ। यो पाठ्यक्रम शुरुआतीहरूका लागि तयार गरिएको हो र आधारभूत अवधारणादेखि उत्पादनका लागि तयार एप्लिकेसन निर्माण गर्नेसम्म समेट्छ।

**मुख्य प्रविधिहरू:**
- Python 3.12+ (Python 3.14.11 सिफारिस गरिएको) यी लाइब्रेरीहरूसहित: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js र यी लाइब्रेरीहरूसहितको JavaScript: `openai` (Azure OpenAI र Microsoft Foundry Models, दुवै यसमार्फत `/openai/v1/` एन्डपोइन्ट)
- बीटा `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 2026-08-26 मा सेवा बन्द गरिएको थियो; यसको प्रयोग नगर्नुहोस्—यसको सट्टा Foundry `openai` एन्डपोइन्टमा आधारित SDK `/openai/v1/` प्रयोग गर्नुहोस्
- Azure OpenAI Service, OpenAI API र Microsoft Foundry Models (GitHub Models को सेवा 2026 जुलाईको अन्त्यमा बन्द गरिएको थियो)
- अन्तरक्रियात्मक सिकाइका लागि Jupyter Notebooks
- एकरूप विकास वातावरणका लागि Dev Containers

**रिपोजिटरीको संरचना:**
- क्रमाङ्कित २१ वटा पाठ निर्देशिकाहरू (00-21) जसमा README, कोडका उदाहरण र अभ्यासहरू छन्
- बहुविध कार्यान्वयनहरू: Python, TypeScript र कहिलेकाहीँ .NET का उदाहरणहरू
- ४० भन्दा बढी भाषाका संस्करणहरू भएको अनुवाद निर्देशिका
- मार्फत केन्द्रीकृत कन्फिगरेसन `.env` फाइल (लाई `.env.copy` टेम्प्लेटका रूपमा प्रयोग गर्नुहोस्)

## सेटअप आदेशहरू

### रिपोजिटरीको प्रारम्भिक सेटअप

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python वातावरण सेटअप

नयाँ वातावरणका लागि Python 3.14.11 प्रयोग गर्नुहोस्। समर्थित न्यूनतम संस्करण Python 3.12 हो।
आफ्नै requirements फाइल भएका पाठहरूका लागि छुट्टै वातावरण बनाउनुहोस्।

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

### Dev Container सेटअप (सिफारिस गरिएको)

रिपोजिटरीमा एउटा `.devcontainer` GitHub Codespaces वा VS Code Dev Containers का लागि कन्फिगरेसन समावेश छ:

1. रिपोजिटरीलाई GitHub Codespaces वा Dev Containers एक्सटेन्सनसहित VS Code मा खोल्नुहोस्
2. Dev Container ले स्वचालित रूपमा:
   - बाट Python निर्भरताहरू स्थापना गर्नेछ `requirements.txt`
   - सिर्जनापछि चल्ने स्क्रिप्ट चलाउनेछ (`.devcontainer/post-create.sh`)
   - Jupyter कर्नेल सेटअप गर्नेछ

## विकास कार्यप्रवाह

### वातावरणीय चलहरू

API पहुँच चाहिने सबै पाठहरूले यसमा परिभाषित वातावरणीय चलहरू प्रयोग गर्छन् `.env`:

- `OPENAI_API_KEY` OpenAI API का लागि
- `AZURE_OPENAI_API_KEY` Microsoft Foundry मा Azure OpenAI का लागि (Azure OpenAI Service अब Microsoft Foundry को भाग हो: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` Azure OpenAI एन्डपोइन्ट URL (Foundry स्रोतको एन्डपोइन्ट)
- `AZURE_OPENAI_DEPLOYMENT` च्याट कम्प्लिसन मोडेल डिप्लोइमेन्टको नाम (पाठ्यक्रमको पूर्वनिर्धारित मान: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` एम्बेडिङ मोडेल डिप्लोइमेन्टको नाम (पाठ्यक्रमको पूर्वनिर्धारित मान: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` API संस्करण (पूर्वनिर्धारित: `2024-10-21`)
- `HUGGING_FACE_API_KEY` Hugging Face मोडेलहरूका लागि
- `AZURE_INFERENCE_ENDPOINT` Microsoft Foundry स्रोतको आधार URL (जस्तै `https://<resource-name>.services.ai.azure.com`, बिना `/models` प्रत्यय) बहु-प्रदायक मोडेल क्याटलगका लागि; नमुनाहरूले थप्छन् `/openai/v1/` र `openai` SDK प्रयोग गर्छन्
- `AZURE_INFERENCE_CREDENTIAL` Microsoft Foundry Models API कुञ्जी (बन्द गरिएको यसको ठाउँमा प्रयोग हुन्छ `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` तर्क नगर्ने मोडेल (जस्तै `Llama-3.3-70B-Instruct`) द्वारा प्रयोग गरिएको `temperature` नमुनाहरूमा, किनकि तर्क गर्ने मोडेलहरूले नमुना-चयन नियन्त्रणहरू समर्थन गर्दैनन्

### मोडेलसम्बन्धी परिपाटीहरू (महत्त्वपूर्ण)

- **पूर्वनिर्धारित च्याट मोडेल हो `gpt-5-mini`** —हालको, अब प्रयोगमा नरहेको भनी चिन्हित नगरिएको **तर्क गर्ने** मोडेल। 2026 सम्ममा तापक्रम सेट गर्न मिल्ने पुराना "mini" मोडेलहरू (`gpt-4o-mini`, `gpt-4.1-mini`) सेवा बन्द गरिँदै *छन्*, त्यसैले पाठ्यक्रमले GPT-5 परिवारलाई मानकका रूपमा प्रयोग गर्छ।
- **तर्क गर्ने मोडेलहरूले `temperature` र `top_p`**, अस्वीकार गर्छन् र यसको सट्टा `max_output_tokens` (Responses API) / `max_completion_tokens` (च्याट कम्प्लिसनहरू) को प्रयोग गर्छन् `max_tokens`। नमुनाहरूमा **न** थप्नुहोस् `temperature`/`top_p`/`max_tokens` जसले कल गर्छन् `gpt-5-mini`.
- **देखाउन `temperature`**, नमुनाहरूले **Llama** मोडेल (`Llama-3.3-70B-Instruct`) Microsoft Foundry Models एन्डपोइन्टमार्फत (`AZURE_INFERENCE_CHAT_MODEL`)प्रयोग गर्छन्। तर्क गर्ने मोडेललाई नमुना-चयन सेटिङहरूभन्दा प्रॉम्प्ट इन्जिनियरिङ र तर्क नियन्त्रणहरूद्वारा निर्देशित गर्नुहोस्।
- **फाइन-ट्युनिङ (पाठ १८)** मा `gpt-4.1-mini`: GPT-5 ले केवल reinforcement fine-tuning समर्थन गर्छ (RFT), supervised fine-tuning होइन (SFT) जुन त्यहाँ देखाइएको छ।
- पाठ २० (Mistral) र पाठ २१ (Meta) राख्छन् `temperature`/`max_tokens` किनकि तिनले Mistral/र Llama मोडेलहरूलाई लक्षित गर्छन्, जसले तिनलाई समर्थन गर्छन्।

### Python का उदाहरणहरू चलाउने

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript का उदाहरणहरू चलाउने

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebooks चलाउने

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### विभिन्न प्रकारका पाठहरूसँग काम गर्ने

- **"Learn" पाठहरू**: README.md कागजात र अवधारणाहरूमा ध्यान दिनुहोस्
- **"Build" पाठहरू**: Python र TypeScript मा चल्ने कोडका उदाहरणहरू समावेश गर्छन्
- प्रत्येक पाठमा सिद्धान्त, कोडको चरणबद्ध व्याख्या र भिडियो सामग्रीका लिङ्कहरू भएको README.md हुन्छ

## कोड शैलीसम्बन्धी निर्देशिका

### Python

- प्रयोग गर्नुहोस् `python-dotenv` वातावरणीय चलहरूको व्यवस्थापनका लागि
- आयात गर्नुहोस् `openai` API सँग अन्तरक्रियाका लागि लाइब्रेरी
- प्रयोग गर्नुहोस् `pylint` कोड जाँचका लागि (केही उदाहरणहरूमा सरलताका लागि `# pylint: disable=all` समावेश छ)
- PEP 8 नामकरण परिपाटी पालना गर्नुहोस्
- API प्रमाणपत्रहरू यसमा राख्नुहोस् `.env` फाइलमा, कोडमा कहिल्यै नराख्नुहोस्

### TypeScript

- प्रयोग गर्नुहोस् `dotenv` वातावरणीय चलहरूका लागि प्याकेज
- TypeScript कन्फिगरेसन `tsconfig.json` प्रत्येक एपका लागि
- प्रयोग गर्नुहोस् `openai` Azure OpenAI र Microsoft Foundry Models दुवैका लागि प्याकेज (क्लाइन्टलाई `/openai/v1/` एन्डपोइन्टमा लक्षित गर्नुहोस्)कल गर्नुहोस् `client.responses.create` जस्तै OpenAI मोडेलहरूका लागि `gpt-5-mini`प्रयोग गर्नुहोस् `client.chat.completions.create` गैर-OpenAI मोडेलहरूका लागि (जस्तै Llama, Mistral) र `temperature` डेमोहरूका लागि
- प्रयोग गर्नुहोस् `nodemon` स्वचालित पुनःलोडसहित विकासका लागि
- चलाउनुअघि बिल्ड गर्नुहोस्: `npm run build` त्यसपछि `npm start`

### सामान्य परिपाटीहरू

- कोडका उदाहरणहरू सरल र सिकाइकेन्द्रित राख्नुहोस्
- मुख्य अवधारणाहरू बुझाउने टिप्पणीहरू समावेश गर्नुहोस्
- प्रत्येक पाठको कोड स्वयंपूर्ण र चलाउन मिल्ने हुनुपर्छ
- एकरूप नामकरण प्रयोग गर्नुहोस्: `aoai-` Azure OpenAI का लागि उपसर्ग, `oai-` OpenAI API का लागि `githubmodels-` Microsoft Foundry Models का लागि (GitHub Models को समयदेखि कायम रहेको पुरानो उपसर्ग)

## कागजातसम्बन्धी निर्देशिका

### Markdown शैली

- वर्णनात्मक Markdown लिङ्कहरू प्रयोग गर्नुहोस्; लिङ्कको पाठ वर्ग कोष्ठकमा र URL गोल कोष्ठकमा राख्नुहोस्
- सापेक्ष लिङ्कहरू यीबाट सुरु हुनुपर्छ `./` वा `../`
- Microsoft डोमेनका सबै लिङ्कमा ट्र्याकिङ ID हुनुपर्छ: `?WT.mc_id=academic-105485-koreyst`
- बनाइएको `translations/` निर्देशिकाभित्रका लिङ्कहरूलाई ट्र्याकिङ ID आवश्यक पर्दैन; तर तिनका लक्षित फाइलहरू भने अवश्य हुनुपर्छ
- URL मा कुनै देश-विशेषका लोकेलहरू नराख्नुहोस् (जस्तै `/en-us/`)
- तस्बिरहरू यसमा राख्नुहोस् `./images` वर्णनात्मक नाम भएको फोल्डर
- फाइल नाममा अङ्ग्रेजी अक्षर, सङ्ख्या र हाइफन प्रयोग गर्नुहोस्

### अनुवाद समर्थन

- रिपोजिटरीले स्वचालित GitHub Actions मार्फत ४० भन्दा बढी भाषालाई समर्थन गर्छ
- अनुवादहरू यसमा राखिएका छन् `translations/` निर्देशिकामा
- आंशिक अनुवादहरू पेस नगर्नुहोस्
- मेसिनबाट गरिएका अनुवाद स्वीकार गरिँदैनन्
- अनुवादित तस्बिरहरू यसमा राखिएका छन् `translated_images/` निर्देशिकामा

## परीक्षण र प्रमाणीकरण

### पेस गर्नुअघिका जाँचहरू

यो रिपोजिटरीले प्रमाणीकरणका लागि GitHub Actions प्रयोग गर्छ। PR पेस गर्नुअघि:

1. **Markdown लिङ्कहरू जाँच्नुहोस्**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **म्यानुअल परीक्षण**:
   - Python का उदाहरणहरू परीक्षण गर्नुहोस्: venv सक्रिय गरेर स्क्रिप्टहरू चलाउनुहोस्
   - TypeScript का उदाहरणहरू परीक्षण गर्नुहोस्: `npm install`, `npm run build`, `npm start`
   - वातावरणीय चलहरू सही रूपमा कन्फिगर भएका छन् भनी जाँच्नुहोस्
   - API कुञ्जीहरूले कोडका उदाहरणहरूसँग काम गर्छन् भनी जाँच्नुहोस्

3. **कोडका उदाहरणहरू**:
   - सबै कोड त्रुटिबिना चल्छ भनी सुनिश्चित गर्नुहोस्
   - लागू हुने अवस्थामा Azure OpenAI र OpenAI API दुवैबाट परीक्षण गर्नुहोस्
   - समर्थित ठाउँमा उदाहरणहरू Microsoft Foundry Models सँग काम गर्छन् भनी जाँच्नुहोस्

### स्वचालित परीक्षणहरू

रिपोजिटरीको मूल निर्देशिकाबाट साझा उपयोगिता परीक्षणहरू र वैज्ञानिक नमुनाका regression जाँचहरू चलाउनुहोस्:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

वैज्ञानिक जाँचहरूले वास्तविक संख्यात्मक लाइब्रेरीहरू र कृत्रिम
प्रदायक प्रतिक्रियाहरू प्रयोग गरी notebook कोड चलाउँछन्। तिनले бодит मोडेल उपलब्धता, प्रमाणपत्र वा
सेवाको व्यवहार प्रमाणीकरण गर्दैनन्। प्रत्यक्ष प्रदायक जाँचहरू अलग राख्नुहोस् र तिनका गोप्य विवरण कहिल्यै कमिट नगर्नुहोस्।

## Pull Request का निर्देशिका

### पेस गर्नुअघि

1. लागू हुने अवस्थामा Python र TypeScript दुवैमा कोड परिवर्तनहरू परीक्षण गर्नुहोस्
2. Markdown प्रमाणीकरण चलाउनुहोस् (PR मा स्वचालित रूपमा चलाइन्छ)
3. सबै Microsoft URL मा ट्र्याकिङ ID छन् भनी सुनिश्चित गर्नुहोस्
4. सापेक्ष लिङ्कहरू मान्य छन् भनी जाँच्नुहोस्
5. तस्बिरहरू सही रूपमा सन्दर्भित छन् भनी सुनिश्चित गर्नुहोस्

### PR शीर्षकको ढाँचा

- वर्णनात्मक शीर्षक प्रयोग गर्नुहोस्: `[Lesson 06] Fix Python example typo` वा `Update README for lesson 08`
- लागू हुने अवस्थामा issue नम्बरहरू उल्लेख गर्नुहोस्: `Fixes #123`

### PR को विवरण

- के परिवर्तन गरियो र किन गरियो भन्ने कुरा खुलाउनुहोस्
- सम्बन्धित issue हरूमा लिङ्क गर्नुहोस्
- कोड परिवर्तनका लागि कुन-कुन उदाहरण परीक्षण गरियो भन्ने बताउनुहोस्
- अनुवादसम्बन्धी PR का लागि पूर्ण अनुवादका सबै फाइल समावेश गर्नुहोस्

### योगदानका आवश्यकताहरू

- Microsoft CLA मा हस्ताक्षर गर्नुहोस् (पहिलो PR मा स्वचालित रूपमा)
- परिवर्तन गर्नुअघि रिपोजिटरीलाई आफ्नो खातामा fork गर्नुहोस्
- प्रत्येक तार्किक परिवर्तनका लागि एउटा PR (असम्बन्धित सुधारहरू नमिसाउनुहोस्)
- सम्भव भएसम्म PR लाई सीमित र सानो राख्नुहोस्

## सामान्य कार्यप्रवाहहरू

### नयाँ कोड उदाहरण थप्ने

1. उपयुक्त पाठ निर्देशिकामा जानुहोस्
2. यसमा उदाहरण सिर्जना गर्नुहोस् `python/` वा `typescript/` उपनिर्देशिका
3. नामकरण परिपाटी पालना गर्नुहोस्: `{provider}-{example-name}.{py|ts|js}`
4. वास्तविक API प्रमाणपत्रहरू प्रयोग गरी परीक्षण गर्नुहोस्
5. कुनै नयाँ वातावरणीय चल पाठको README मा उल्लेख गर्नुहोस्

### कागजात अद्यावधिक गर्ने

1. पाठ निर्देशिकाको README.md सम्पादन गर्नुहोस्
2. Markdown निर्देशिका पालना गर्नुहोस् (ट्र्याकिङ ID, सापेक्ष लिङ्कहरू)
3. अनुवाद अद्यावधिक गर्ने काम GitHub Actions ले गर्छ (हातैले सम्पादन नगर्नुहोस्)
4. सबै लिङ्क मान्य छन् भनी जाँच्नुहोस्

### Dev Containers सँग काम गर्ने

1. रिपोजिटरीमा समावेश छ `.devcontainer/devcontainer.json`
2. सिर्जनापछिको स्क्रिप्टले Python निर्भरताहरू स्वचालित रूपमा स्थापना गर्छ
3. Python र Jupyter का एक्सटेन्सनहरू पहिले नै कन्फिगर गरिएका छन्
4. वातावरण आधारित छ `mcr.microsoft.com/devcontainers/universal:2.13`मा, Python feature ले Python 3.14.11 चयन गरेको छ

## डिप्लोयमेन्ट र प्रकाशन

यो सिकाइका लागि बनाइएको रिपोजिटरी हो—यसमा डिप्लोयमेन्ट प्रक्रिया छैन। पाठ्यक्रम यी माध्यमबाट प्रयोग गरिन्छ:

1. **GitHub रिपोजिटरी**: कोड र कागजातमा प्रत्यक्ष पहुँच
2. **GitHub Codespaces**: पहिल्यै कन्फिगर गरिएको सेटअपसहितको तत्काल विकास वातावरण
3. **Microsoft Learn**: सामग्री आधिकारिक सिकाइ प्लेटफर्ममा पुनःप्रकाशित हुन सक्छ
4. **docsify**: Markdown बाट बनाइएको कागजात साइट (हेर्नुहोस् `docsifytopdf.js` र `package.json`)

### कागजात साइट निर्माण गर्ने

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## समस्या निवारण

### सामान्य समस्याहरू

**Python आयातसम्बन्धी त्रुटिहरू**:
- भर्चुअल वातावरण सक्रिय छ भनी सुनिश्चित गर्नुहोस्
- चलाउनुहोस् `pip install -r requirements.txt`
- Python संस्करण 3.12 वा पछिको छ भनी जाँच्नुहोस् (3.14.11 सिफारिस गरिएको)

**TypeScript बिल्डसम्बन्धी त्रुटिहरू**:
- चलाउनुहोस् `npm install` निर्दिष्ट एप निर्देशिकामा
- Node.js संस्करण उपयुक्त छ भनी जाँच्नुहोस्
- मेटाउनुहोस् `node_modules` र आवश्यक परे पुनः स्थापना गर्नुहोस्

**API प्रमाणीकरणसम्बन्धी त्रुटिहरू**:
- जाँच्नुहोस् `.env` फाइल छ र त्यसमा सही मानहरू छन्
- API कुञ्जीहरू मान्य छन् र म्याद सकिएका छैनन् भनी जाँच्नुहोस्
- आफ्नो क्षेत्रका लागि एन्डपोइन्ट URL सही छन् भनी सुनिश्चित गर्नुहोस्

**वातावरणीय चलहरू हराइरहेका छन्**:
- प्रतिलिपि गर्नुहोस् `.env.copy` बाट `.env`
- तपाईंले काम गरिरहेको पाठका लागि आवश्यक सबै मानहरू भर्नुहोस्
- अद्यावधिक गरेपछि एप्लिकेसन पुनः सुरु गर्नुहोस् `.env`

## थप स्रोतहरू

- [पाठ्यक्रम सेटअप निर्देशिका](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [योगदान निर्देशिका](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [आचारसंहिता](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [सुरक्षा नीति](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [उन्नत कोड नमुनाहरूको सङ्ग्रह](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## परियोजनासम्बन्धी विशेष टिप्पणीहरू

- यो एउटा **शैक्षिक रिपोजिटरी** हो, उत्पादन प्रयोजनको कोडमा होइन सिकाइमा केन्द्रित
- उदाहरणहरू अवधारणा सिकाउन जानाजानी सरल र केन्द्रित राखिएका छन्
- कोडको गुणस्तर र शैक्षिक स्पष्टताबीच सन्तुलन राखिएको छ
- प्रत्येक पाठ स्वयंपूर्ण छ र छुट्टै रूपमा पूरा गर्न सकिन्छ
- रिपोजिटरीले धेरै API प्रदायकहरूलाई समर्थन गर्छ: Azure OpenAI, OpenAI, Microsoft Foundry Models र Foundry Local तथा Ollama जस्ता अफलाइन प्रदायकहरू
- सामग्री स्वचालित अनुवाद कार्यप्रवाहहरूसहित बहुभाषिक छ
- प्रश्न र सहयोगका लागि Discord मा सक्रिय समुदाय

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->