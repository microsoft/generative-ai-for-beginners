# AGENTS.md

## परियोजनाको अवलोकन

यस भण्डारमा जेनेरेटिभ AI का आधारभूत कुराहरू र एप्लिकेसन विकास सिकाउने २१ पाठहरूको विस्तृत पाठ्यक्रम छ। यो पाठ्यक्रम शुरुआतीहरूका लागि बनाइएको हो र आधारभूत अवधारणादेखि उत्पादनका लागि तयार एप्लिकेसन निर्माणसम्मका विषय समेट्छ।

**मुख्य प्रविधिहरू:**
- लाइब्रेरीसहित Python 3.9+: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js र लाइब्रेरीसहित JavaScript: `openai` (Azure OpenAI र Microsoft Foundry Models, दुवै निम्नमार्फत `/openai/v1/` एन्डपोइन्ट)
- बिटा `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK 2026-08-26 मा बन्द गरिएको थियो; यसलाई प्रयोग नगर्नुहोस्—यसको सट्टा Foundry `openai` एन्डपोइन्टसँगको SDK `/openai/v1/` प्रयोग गर्नुहोस्
- Azure OpenAI Service, OpenAI API, र Microsoft Foundry Models (GitHub Models जुलाई २०२६ को अन्त्यमा बन्द गरिएको थियो)
- अन्तरक्रियात्मक सिकाइका लागि Jupyter Notebooks
- एकरूप विकास वातावरणका लागि Dev Containers

**भण्डारको संरचना:**
- नम्बर दिइएका २१ वटा पाठ निर्देशिका (00-21) जसमा README, कोड उदाहरण र अभ्यासहरू छन्
- बहुविध कार्यान्वयनहरू: Python, TypeScript र कहिलेकाहीँ .NET का उदाहरणहरू
- ४० भन्दा बढी भाषाका संस्करणहरू भएको अनुवाद निर्देशिका
- केन्द्रीकृत कन्फिगरेसन `.env` फाइलमार्फत (प्रयोग गर्नुहोस् `.env.copy` ढाँचाका रूपमा)

## सेटअप आदेशहरू

### प्रारम्भिक भण्डार सेटअप

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python वातावरण सेटअप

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

भण्डारमा `.devcontainer` GitHub Codespaces वा VS Code Dev Containers का लागि कन्फिगरेसन समावेश छ:

1. Dev Containers एक्सटेन्सनसहित GitHub Codespaces वा VS Code मा भण्डार खोल्नुहोस्
2. Dev Container ले स्वचालित रूपमा:
   - बाट Python निर्भरताहरू स्थापना गर्नेछ `requirements.txt`
   - पोस्ट-क्रिएट स्क्रिप्ट चलाउनेछ (`.devcontainer/post-create.sh`)
   - Jupyter कर्नेल सेटअप गर्नेछ

## विकास कार्यप्रवाह

### वातावरणका चरहरू

API पहुँच आवश्यक पर्ने सबै पाठहरूले मा परिभाषित वातावरणका चरहरू प्रयोग गर्छन् `.env`:

- `OPENAI_API_KEY` - OpenAI API का लागि
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry मा Azure OpenAI का लागि (Azure OpenAI Service अहिले Microsoft Foundry को भाग हो: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI एन्डपोइन्ट URL (Foundry स्रोतको एन्डपोइन्ट)
- `AZURE_OPENAI_DEPLOYMENT` - Chat completion मोडेल डिप्लोयमेन्टको नाम (पाठ्यक्रमको पूर्वनिर्धारित मान: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Embeddings मोडेल डिप्लोयमेन्टको नाम (पाठ्यक्रमको पूर्वनिर्धारित मान: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - API संस्करण (पूर्वनिर्धारित: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face मोडेलहरूका लागि
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry स्रोतको आधार URL (उदाहरणका लागि `https://<resource-name>.services.ai.azure.com`, कुनै `/models` प्रत्यय छैन) बहु-प्रदायक मोडेल क्याटलगका लागि; नमुनाहरूले थप्छन् `/openai/v1/` र प्रयोग गर्छन् `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API कुञ्जी (बन्द गरिएको लाई प्रतिस्थापन गर्छ `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` कारण नखोज्ने मोडेल (उदाहरणका लागि `Llama-3.3-70B-Instruct`) द्वारा प्रयोग गरिने `temperature` नमुनाहरू, किनकि reasoning मोडेलहरूले sampling नियन्त्रणहरू समर्थन गर्दैनन्

### मोडेलसम्बन्धी परिपाटीहरू (महत्त्वपूर्ण)

- **पूर्वनिर्धारित chat मोडेल हो `gpt-5-mini`** - हालको, अप्रचलित नभएको **reasoning** मोडेल। २०२६ सम्ममा तापक्रम नियन्त्रण गर्न सकिने पुराना "mini" मोडेलहरू (`gpt-4o-mini`, `gpt-4.1-mini`) हुँदैछन् *अप्रचलित*, त्यसैले पाठ्यक्रमले GPT-5 परिवारलाई मानक बनाएको छ।
- **Reasoning मोडेलहरूले अस्वीकार गर्छन् `temperature` र `top_p`**, र प्रयोग गर्छन् `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) को सट्टा `max_tokens`. नमुनाहरूमा **नथप्नुहोस्** सहितका `temperature`/`top_p`/`max_tokens` जसले कल गर्छन् `gpt-5-mini`.
- **देखाउन `temperature`**, नमुनाहरूले प्रयोग गर्छन् **Llama** मोडेल (`Llama-3.3-70B-Instruct`) Microsoft Foundry Models एन्डपोइन्टमार्फत (`AZURE_INFERENCE_CHAT_MODEL`). Sampling विकल्पहरूको सट्टा prompt engineering र reasoning नियन्त्रणहरूद्वारा reasoning मोडेलहरूलाई निर्देशित गर्नुहोस्।
- **फाइन-ट्युनिङ (पाठ १८)** मा राखिएको छ `gpt-4.1-mini`: GPT-5 ले reinforcement fine-tuning मात्र समर्थन गर्छ (RFT), supervised fine-tuning होइन (SFT) त्यहाँ देखाइएको।
- पाठहरू २० (Mistral) र २१ (Meta) राख्छन् `temperature`/`max_tokens` किनकि तिनले Mistral/Llama मोडेलहरूलाई लक्षित गर्छन्, जसले यी समर्थन गर्छन्।

### Python उदाहरणहरू चलाउने

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript उदाहरणहरू चलाउने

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

- **""सिक्नुहोस्" पाठहरू**: README.md कागजात र अवधारणाहरूमा केन्द्रित हुनुहोस्
- **""निर्माण गर्नुहोस्" पाठहरू**: Python र TypeScript मा कार्यरत कोड उदाहरणहरू समावेश गर्नुहोस्
- प्रत्येक पाठमा सिद्धान्त, कोडको व्याख्या र भिडियो सामग्रीका लिङ्कहरू भएको README.md हुन्छ

## कोड शैलीसम्बन्धी निर्देशनहरू

### Python

- प्रयोग गर्नुहोस् `python-dotenv` वातावरणका चरहरू व्यवस्थापन गर्न
- इम्पोर्ट गर्नुहोस् `openai` API अन्तरक्रियाका लागि लाइब्रेरी
- प्रयोग गर्नुहोस् `pylint` लिन्टिङका लागि (केही उदाहरणहरूमा सरलताका लागि `# pylint: disable=all` समावेश छ)
- PEP 8 नामकरण परिपाटीहरू पालना गर्नुहोस्
- API प्रमाणपत्रहरू राख्नुहोस् `.env` फाइलमा, कोडमा कहिल्यै होइन

### TypeScript

- प्रयोग गर्नुहोस् `dotenv` वातावरणका चरहरूका लागि प्याकेज
- TypeScript कन्फिगरेसन `tsconfig.json` प्रत्येक एपका लागि
- प्रयोग गर्नुहोस् `openai` Azure OpenAI र Microsoft Foundry Models दुवैका लागि प्याकेज (क्लाइन्टलाई `/openai/v1/` एन्डपोइन्टमा लक्षित गर्नुहोस्). OpenAI का मोडेलहरू, जस्तै `client.responses.create` का लागि कल गर्नुहोस् `gpt-5-mini`; गैर-OpenAI मोडेलहरूका लागि प्रयोग गर्नुहोस् `client.chat.completions.create` जस्तै (Llama, Mistral) र `temperature` डेमोहरूका लागि
- प्रयोग गर्नुहोस् `nodemon` स्वचालित पुनःलोडसहित विकासका लागि
- चलाउनुअघि बिल्ड गर्नुहोस्: `npm run build` त्यसपछि `npm start`

### सामान्य परिपाटीहरू

- कोड उदाहरणहरू सरल र शिक्षामूलक राख्नुहोस्
- मुख्य अवधारणाहरू व्याख्या गर्ने टिप्पणीहरू समावेश गर्नुहोस्
- प्रत्येक पाठको कोड आफैँमा पूर्ण र चलाउन मिल्ने हुनुपर्छ
- एकरूप नामकरण प्रयोग गर्नुहोस्: `aoai-` Azure OpenAI का लागि उपसर्ग, `oai-` OpenAI API का लागि, `githubmodels-` Microsoft Foundry Models का लागि (GitHub Models को समयदेखिको पुरानो उपसर्ग कायम राखिएको)

## कागजातसम्बन्धी निर्देशनहरू

### Markdown शैली

- सबै URL लाई यस ढाँचामा राख्नुपर्छ `[text](../../url)` कुनै अतिरिक्त खाली ठाउँबिना
- सापेक्ष लिङ्कहरू यसबाट सुरु हुनुपर्छ `./` वा `../`
- Microsoft डोमेनका सबै लिङ्कमा ट्र्याकिङ ID हुनुपर्छ: `?WT.mc_id=academic-105485-koreyst`
- URL मा कुनै देश-विशिष्ट लोकेल नराख्नुहोस् (यसबाट बच्नुहोस् `/en-us/`)
- तस्बिरहरू यस फोल्डरमा राखिएका छन् `./images` वर्णनात्मक नामसहितको फोल्डर
- फाइलनाममा अङ्ग्रेजी अक्षर, सङ्ख्या र ड्यास प्रयोग गर्नुहोस्

### अनुवाद सहयोग

- भण्डारले स्वचालित GitHub Actions मार्फत ४० भन्दा बढी भाषालाई समर्थन गर्छ
- अनुवादहरू यसमा राखिएका छन् `translations/` निर्देशिका
- आंशिक अनुवाद पेश नगर्नुहोस्
- मेसिनबाट गरिएका अनुवाद स्वीकार्य छैनन्
- अनुवादित तस्बिरहरू यसमा राखिएका छन् `translated_images/` निर्देशिका

## परीक्षण र प्रमाणीकरण

### पेश गर्नुअघिका जाँचहरू

यो भण्डारले प्रमाणीकरणका लागि GitHub Actions प्रयोग गर्छ। PR पेश गर्नुअघि:

1. **Markdown लिङ्कहरू जाँच गर्नुहोस्**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **म्यानुअल परीक्षण**:
   - Python उदाहरणहरू परीक्षण गर्नुहोस्: venv सक्रिय गरी स्क्रिप्टहरू चलाउनुहोस्
   - TypeScript उदाहरणहरू परीक्षण गर्नुहोस्: `npm install`, `npm run build`, `npm start`
   - वातावरणका चरहरू ठीकसँग कन्फिगर गरिएका छन् भनी पुष्टि गर्नुहोस्
   - कोड उदाहरणहरूसँग API कुञ्जीहरू काम गर्छन् कि जाँच गर्नुहोस्

3. **कोड उदाहरणहरू**:
   - सबै कोड त्रुटिबिना चल्छन् भनी सुनिश्चित गर्नुहोस्
   - लागू हुने अवस्थामा Azure OpenAI र OpenAI API दुवैबाट परीक्षण गर्नुहोस्
   - समर्थित ठाउँमा उदाहरणहरू Microsoft Foundry Models सँग काम गर्छन् भनी पुष्टि गर्नुहोस्

### स्वचालित परीक्षण छैनन्

यो ट्युटोरियल र उदाहरणहरूमा केन्द्रित शैक्षिक भण्डार हो। चलाउनुपर्ने युनिट परीक्षण वा एकीकरण परीक्षण छैनन्। प्रमाणीकरण मुख्यतः यी हुन्:
- कोड उदाहरणहरूको म्यानुअल परीक्षण
- Markdown प्रमाणीकरणका लागि GitHub Actions
- शैक्षिक सामग्रीको समुदायबाट समीक्षा

## Pull Request का निर्देशनहरू

### पेश गर्नुअघि

1. लागू हुने अवस्थामा Python र TypeScript दुवैमा कोड परिवर्तनहरू परीक्षण गर्नुहोस्
2. Markdown प्रमाणीकरण चलाउनुहोस् (PR मा स्वचालित रूपमा सुरु हुन्छ)
3. सबै Microsoft URL मा ट्र्याकिङ ID छन् भनी सुनिश्चित गर्नुहोस्
4. सापेक्ष लिङ्कहरू वैध छन् भनी जाँच गर्नुहोस्
5. तस्बिरहरू ठीकसँग सन्दर्भ गरिएका छन् भनी पुष्टि गर्नुहोस्

### PR शीर्षकको ढाँचा

- वर्णनात्मक शीर्षक प्रयोग गर्नुहोस्: `[Lesson 06] Fix Python example typo` वा `Update README for lesson 08`
- लागू हुने अवस्थामा इश्यू नम्बरहरू उल्लेख गर्नुहोस्: `Fixes #123`

### PR विवरण

- के परिवर्तन गरियो र किन भनेर व्याख्या गर्नुहोस्
- सम्बन्धित इश्यूसँग लिङ्क गर्नुहोस्
- कोड परिवर्तनका लागि कुन उदाहरणहरू परीक्षण गरिए भनेर उल्लेख गर्नुहोस्
- अनुवादसम्बन्धी PR का लागि पूर्ण अनुवादका सबै फाइल समावेश गर्नुहोस्

### योगदानका आवश्यकताहरू

- Microsoft CLA मा हस्ताक्षर गर्नुहोस् (पहिलो PR मा स्वचालित रूपमा)
- परिवर्तन गर्नुअघि भण्डारलाई आफ्नो खातामा फोर्क गर्नुहोस्
- प्रत्येक तार्किक परिवर्तनका लागि एउटा PR (असम्बन्धित सुधारहरू एकै ठाउँमा नमिसाउनुहोस्)
- सम्भव भएसम्म PR लाई केन्द्रित र सानो राख्नुहोस्

## सामान्य कार्यप्रवाहहरू

### नयाँ कोड उदाहरण थप्ने

1. उपयुक्त पाठ निर्देशिकामा जानुहोस्
2. यसमा उदाहरण सिर्जना गर्नुहोस् `python/` वा `typescript/` उपनिर्देशिका
3. नामकरण परिपाटी पालना गर्नुहोस्: `{provider}-{example-name}.{py|ts|js}`
4. वास्तविक API प्रमाणपत्रहरूसँग परीक्षण गर्नुहोस्
5. पाठको README मा नयाँ वातावरणका चरहरू उल्लेख गर्नुहोस्

### कागजात अद्यावधिक गर्ने

1. पाठ निर्देशिकाको README.md सम्पादन गर्नुहोस्
2. Markdown निर्देशनहरू पालना गर्नुहोस् (ट्र्याकिङ ID, सापेक्ष लिङ्कहरू)
3. अनुवाद अद्यावधिक GitHub Actions बाट गरिन्छ (हातैले सम्पादन नगर्नुहोस्)
4. सबै लिङ्क वैध छन् भनी परीक्षण गर्नुहोस्

### Dev Containers सँग काम गर्ने

1. भण्डारमा समावेश छ `.devcontainer/devcontainer.json`
2. पोस्ट-क्रिएट स्क्रिप्टले Python निर्भरताहरू स्वचालित रूपमा स्थापना गर्छ
3. Python र Jupyter का एक्सटेन्सनहरू पहिल्यै कन्फिगर गरिएका छन्
4. वातावरण यसमा आधारित छ `mcr.microsoft.com/devcontainers/universal:2.11.2`

## डिप्लोयमेन्ट र प्रकाशन

यो सिकाइका लागि बनाइएको भण्डार हो—यसको कुनै डिप्लोयमेन्ट प्रक्रिया छैन। पाठ्यक्रम यी माध्यमबाट प्रयोग गरिन्छ:

1. **GitHub Repository**: कोड र कागजातमा सीधा पहुँच
2. **GitHub Codespaces**: पहिल्यै कन्फिगर गरिएको सेटअपसहितको तुरुन्तै तयार विकास वातावरण
3. **Microsoft Learn**: सामग्री आधिकारिक सिकाइ प्लेटफर्ममा पुनःप्रकाशित हुन सक्छ
4. **docsify**: Markdown बाट बनाइएको कागजात वेबसाइट (हेर्नुहोस् `docsifytopdf.js` र `package.json`)

### कागजात वेबसाइट बनाउने

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## समस्या निवारण

### सामान्य समस्याहरू

**Python इम्पोर्ट त्रुटिहरू**:
- भर्चुअल वातावरण सक्रिय छ भनी सुनिश्चित गर्नुहोस्
- चलाउनुहोस् `pip install -r requirements.txt`
- Python संस्करण 3.9 वा सोभन्दा माथिको छ भनी जाँच गर्नुहोस्

**TypeScript बिल्ड त्रुटिहरू**:
- चलाउनुहोस् `npm install` सम्बन्धित एप निर्देशिकामा
- Node.js संस्करण मिल्दो छ भनी जाँच गर्नुहोस्
- खाली गर्नुहोस् `node_modules` र आवश्यक भएमा पुनः स्थापना गर्नुहोस्

**API प्रमाणीकरण त्रुटिहरू**:
- पुष्टि गर्नुहोस् `.env` फाइल छ र त्यसका मानहरू सही छन्
- API कुञ्जीहरू वैध छन् र म्याद सकिएका छैनन् भनी जाँच गर्नुहोस्
- तपाईंको क्षेत्रका लागि एन्डपोइन्ट URL सही छन् भनी सुनिश्चित गर्नुहोस्

**वातावरणका चरहरू छैनन्**:
- प्रतिलिपि गर्नुहोस् `.env.copy` देखि `.env`
- तपाईंले काम गरिरहेको पाठका सबै आवश्यक मानहरू भर्नुहोस्
- अद्यावधिक गरेपछि आफ्नो एप्लिकेसन पुनः सुरु गर्नुहोस् `.env`

## थप स्रोतहरू

- [पाठ्यक्रम सेटअप निर्देशिका](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [योगदानसम्बन्धी निर्देशनहरू](./CONTRIBUTING.md)
- [आचारसंहिता](./CODE_OF_CONDUCT.md)
- [सुरक्षा नीति](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [उन्नत कोड नमुनाहरूको सङ्ग्रह](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## परियोजनासम्बन्धी विशेष टिप्पणीहरू

- यो एउटा **शैक्षिक भण्डार** हो, उत्पादन कोडका लागि होइन, सिकाइमा केन्द्रित
- अवधारणाहरू सिकाउन उदाहरणहरू जानाजानी सरल र केन्द्रित राखिएका छन्
- शैक्षिक स्पष्टतालाई ध्यानमा राखेर कोडको गुणस्तर सन्तुलित गरिएको छ
- प्रत्येक पाठ आफैँमा पूर्ण छ र छुट्टै पूरा गर्न सकिन्छ
- यो भण्डारले Azure OpenAI, OpenAI, Microsoft Foundry Models र Foundry Local तथा Ollama जस्ता अफलाइन प्रदायकहरूसहित धेरै API प्रदायकहरूलाई समर्थन गर्छ
- सामग्री बहुभाषिक छ र अनुवाद कार्यप्रवाह स्वचालित छन्
- प्रश्न र सहयोगका लागि Discord मा सक्रिय समुदाय

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->