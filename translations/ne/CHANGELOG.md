# परिवर्तन अभिलेख

Generative AI for Beginners पाठ्यक्रमका सबै उल्लेखनीय परिवर्तनहरू यस फाइलमा अभिलेखित छन्।

ढाँचा आधारित छ [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)मा। यो
संस्करणयुक्त सफ्टवेयर प्याकेज नभई सिकाइ पाठ्यक्रम भएकाले, प्रविष्टिहरू मितिअनुसार समूहबद्ध छन्।

## [2026-12-04] — पाठ १७ को एजेन्ट विकास अद्यावधिक

### परिवर्तित

- पाठ १७ को प्राथमिक फ्रेमवर्क Microsoft Agent Framework बनाइयो, र पुराना
  executor र अनुसन्धान परियोजनाका ट्युटोरियलहरूको सट्टा Foundry Models, व्यवस्थित एजेन्ट
  जीवनचक्र, उपकरण अनुमतिहरू, अवलोकनयोग्यता र शिक्षा स्टार्टअपको कार्यप्रवाह राखियो।
- Entra ID, टाइप गरिएका उपकरणहरू
  र सुरक्षित गरिएका सत्रहरू प्रयोग गर्ने, Python 3.11+ का निश्चित नमुना र .NET समकक्ष थपियो; साझा सेटअप निर्देशन र छविको वैकल्पिक पाठ अद्यावधिक गरियो।
- कार्यप्रवाह पुनः चलाउनका लागि उत्पन्न अनुवाद र छवि मेटाडेटा चिन्हित गरियो;
  अनुवाद गरिएका फाइलहरू अपरिवर्तित रहे।

## [2026-11-03] — अवकाशप्राप्त Azure AI Inference SDK बाट स्थानान्तरण

### परिवर्तित

- बिटा `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK लाई
  [2026-08-26 मा अवकाश दिइयो](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  पाठ 04, 06, 07, 08, 11 र 21 का Microsoft Foundry Models नमुनाहरू (`githubmodels-*` र
  `js-githubmodels`) अब स्थिर SDK प्रयोग गर्छन् `openai` Foundry अन्तबिन्दुसँग: `/openai/v1/` का लागि
  `client.responses.create()` र `gpt-5-mini`का लागि `client.chat.completions.create()` को
  Llama `temperature` डेमो र पाठ 21 का Llama मोडेलहरू। पाठ 11 को JS उपकरण-कल नमुनाले अब
  Responses API `function_call` / `function_call_output` आइटमहरू प्रयोग गर्छ।
- `AZURE_INFERENCE_ENDPOINT` अब Foundry स्रोतको आधार URL हो
  (`https://<resource-name>.services.ai.azure.com`, कुनै `/models` प्रत्यय बिना); नमुनाहरूले थप्छन् `/openai/v1/`.
- हटाइयो `azure-ai-inference` बाट `requirements.txt`, `pyproject.toml`, र dev container
  वातावरणबाट, र `@azure-rest/ai-inference` / `@azure/core-auth` मूल रूटबाट
  `js-githubmodels` `package.json` फाइलहरू। Python को न्यूनतम संस्करण बढाएर `openai` बनाइयो `>=1.66.0` (Responses API).

## [2026-07-16] — सामग्री प्रमाणीकरण + पाठ ०९ का छवि सम्पत्तिहरू

### परिवर्तित

- **पाठ १० (कम-कोड AI एपहरू):** अप्रचलित दुईवटा `docs.microsoft.com/powerapps/...` Dataverse
  लिङ्कहरू हालका `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (सक्रिय प्रमाणित लिङ्कहरूसँग अद्यावधिक गरियो).
- **पाठ १७ (AI एजेन्टहरू):** पुरानो मोडेलको उदाहरण र (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) Agent Framework नमुनामा प्लेसहोल्डर डिप्लोयमेन्ट नामलाई आधुनिक बनाइयो
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **रूटमा `README.md`:** छुटेको `?WT.mc_id=academic-105485-koreyst` ट्र्याकिङ ID थपियो
  *Microsoft for Startups* लिङ्कमा।
- **पाठ ०९ का छवि सम्पत्तिहरू** यो मोडेल प्रयोग गरेर पुनः उत्पन्न गरियो: `gpt-image` मोडेल: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, र
  `images/startup.png` (सम्पादनको उदाहरणमा परिवर्तनअघि र/पछिको छवि वास्तविक
  `client.images.edit` कलबाट उत्पन्न मास्क प्रयोग गरी बनाइयो).

### प्रमाणीकरण गरियो

- पाठ ०१, ०३, ०५, १२, १४ र १६ का README हरू जाँच गरियो — सबै अद्यावधिक छन् (सही Microsoft Foundry नामकरण
  र लिङ्कहरू सहित); कुनै परिवर्तन आवश्यक थिएन।
- रिपोजिटरीभित्रका सबै ४१ Markdown फाइलको पूर्ण प्रमाणीकरण चलाइयो (अनुवादहरू बाहेक) यीका लागि
  अप्रचलित दस्तावेज मार्गहरू, `/en-us/` Microsoft स्थानीयकरणहरू, पुराना उत्पादन/मोडेल नामहरू, हराएका ट्र्याकिङ
  ID र बिग्रिएका सापेक्ष लिङ्कहरू/र छविहरू। एउटा मात्रै *Microsoft for Startups* ट्र्याकिङ ID को कमी
  सुधारयोग्य थियो; अन्य सबै सूचनाहरू गलत सकारात्मक भएको पुष्टि गरियो (स्वतः उत्पन्न अनुवाद लिङ्कहरू,
  टिप्पणीका रूपमा राखिएका प्लेसहोल्डरहरू र तेस्रो-पक्षका `/en/` संरचनात्मक URL हरू).

## [2026-07-15] — पाठ ०९ (छवि अनुप्रयोगहरू) GPT Image Models का लागि पुनर्लेखन

### परिवर्तित

- **पाठ ०९ को "Building Image Generation Applications" पुनर्लेखन गरियो"** हालको **`gpt-image`**
  मोडेल परिवारअनुसार (पूर्वनिर्धारित **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` साथै GA)बनाउँदै, र
  पुरानो DALL·E 2/3 सामग्री प्रतिस्थापन गरियो। मुख्य सुधारहरू:
  - `gpt-image` मोडेलहरूले छवि यस रूपमा फर्काउँछन् **base64 (`b64_json`)**, URL होइन। सबै नमुनाहरू अद्यावधिक गरी
    `base64.b64decode(...)` डाउनलोड गर्नुको सट्टा `url` यससँग `requests`.
  - छवि API संस्करण बढाएर `2025-04-01-preview`.
  - बनावटी "temperature" खण्ड हटाइयो (छवि मोडेलहरूले `temperature`) लिँदैनन्, र
    DALL·E-2 मा मात्र उपलब्ध छवि **भिन्नताहरू** सम्बन्धी सामग्रीको सट्टा **छवि सम्पादन** (मास्क/इनपेन्टिङ) खण्ड राखियो।
  - अद्यावधिक गरियो `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, दुवै
    असाइनमेन्ट नोटबुकहरू (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), र .NET `.dib` नोटबुक।

### हटाइयो

- अप्रचलित `python/aoai-app-variation.py` र `python/oai-app-variation.py` नमुना मेटाइयो
  (`images.create_variation` DALL·E-2 मा मात्र उपलब्ध छ र `gpt-image`).
- हटाइएको temperature तुलना खण्डसँग सम्बन्धित ४ वटा अनाथ छवि सम्पत्ति मेटाइयो
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- अनावश्यक `requests` निर्भरता पाठका Python नमुना र requirements बाट हटाइयो।

### प्रमाणीकरण गरियो

- डिप्लोय गरिएको `aoai-app.py` मोडेलसँग अन्त्यदेखि अन्त्यसम्म चलाएर `gpt-image-1.5` base64
  डिकोड/र सेभ गर्ने प्रक्रियाले PNG उत्पादन गर्छ भन्ने पुष्टि गरियो। नोटबुकहरू वैध JSON भएको पुष्टि गरियो।

## [2026-07-14] — पूर्वनिर्धारित मोडेल अद्यावधिक + तर्क गर्ने मोडेलसम्बन्धी निर्देशन

### परिवर्तित

- **पूर्वनिर्धारित च्याट मोडेल `gpt-4o-mini` → `gpt-5-mini`** पाठ्यक्रमभरका चलाउन मिल्ने नमुनाहरूमा,
  दस्तावेज र कन्फिगरेसन अद्यावधिक गरियो। मोडेलको जीवनचक्र स्थितिका कारण यस्तो गरिएको हो: Microsoft Foundry मा,
  `gpt-4o-mini` (2026-10-01 मा अवकाश पाउँछ) र सम्पूर्ण `gpt-4.1` परिवार (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, 2026-10-14 मा अवकाश पाउँछन्) जबकि **अवमूल्यन हुँदैछन्**, र **GPT-5 परिवार
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) सामान्य उपलब्धतामा छ** (2027-02-06 मा अवकाश पाउँछ). अद्यावधिक गरिएका:
  - `.env.copy`, `00-course-setup/03-providers.md` (सिफारिस गरिएका डिप्लोयमेन्ट र `az cognitiveservices`
    डिप्लोय आदेशहरू)र पाठ 04, 06, 07 र 15 का README हरू।
  - पाठ ०६ का Python नमुनाहरू (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) र पाठ ०८ का स्क्रिप्टहरू।
  - TypeScript / पाठ ०६, ०७ र ११ का JavaScript नमुनाहरू, साथै `.dib` यीका .NET नोटबुकहरू
    पाठ ०६ र ०७।
  - पाठ ०४, ०६, ०७ र ११ का असाइनमेन्ट नोटबुकहरू (कोड सेलहरू)साथै `shared/python/api_utils.py`
    docstring उदाहरणहरू।
- **तर्क गर्ने मोडेलका प्यारामिटरसम्बन्धी निर्देशन (नयाँ).** `gpt-5-mini` तर्क गर्ने *मोडेल हो: यसले* समर्थन गर्दैन **।**
  समर्थन `temperature`/`top_p`र यसको सट्टा प्रयोग गर्छ `max_completion_tokens` (च्याट कम्प्लिसन्स) /
  `max_output_tokens` (Responses API) को सट्टा `max_tokens`. त्यसअनुसार:
  - हटाइयो `temperature`/`top_p`/`max_tokens` त्यस्ता नमुनाहरूबाट, जसले अब पूर्वनिर्धारित रूपमा प्रयोग गर्छन् `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, पाठ १५ को RAG README).
  - थपियो **"तर्क गर्ने मोडेलहरूले `temperature`"** सम्बन्धी टिप्पणी पाठ ०६ मा, जसले व्याख्या गर्छ कि
    तर्क गर्ने मोडेलहरूलाई यसमार्फत निर्देशित गरिन्छ **प्रम्प्ट इन्जिनियरिङ + तर्क नियन्त्रणहरू** को सट्टा
    नमुना छनोटका नियन्त्रणहरू, जबकि `temperature`/`top_p` तर्क नगर्ने मोडेलहरूमा मान्य रहन्छन्
    (GPT-4.x, Mistral, Llama, Phi, खुला मोडेलहरू).
- **`gpt-5-mini` फाइन-ट्युनिङ ट्युटोरियलमा प्रयोग गरिएको छैन (पाठ १८).** GPT-5 ले मात्र समर्थन गर्छ
  सुदृढीकरण फाइन-ट्युनिङ (RFT); पाठ १८ को सुपरभाइज्ड फाइन-ट्युनिङ (SFT) को चरणबद्ध अभ्यासमा
  `gpt-4.1-mini`प्रयोग हुन्छ, जसले SFT समर्थन गर्छ/DPO।
- **Temperature डेमोमा Llama मोडेल प्रयोग गरिन्छ.** सिकाइ जारी राख्न `temperature` (तर्क गर्ने मोडेलहरूले कुन कुरा
  अस्वीकार गर्छन्)भनी देखाउन, एउटा `Llama-3.3-70B-Instruct` मोडेल Foundry Models अन्तबिन्दुमार्फत प्रयोग गरिन्छ। एउटा नयाँ
  `AZURE_INFERENCE_CHAT_MODEL` चल थपियो `.env.copy`; पाठ ०४ का/06 `githubmodels` नोटबुक र
  नमुना `06` `js-githubmodels` यसलाई पढ्छ (को सट्टा प्रयोगमा फर्कँदै `Llama-3.3-70B-Instruct`) र आफ्ना
  `temperature`/`top_p`/`max_tokens` डेमोहरू जारी राख्छन्।
- **JS / GPT-5 का लागि .NET नमुनाहरू अद्यावधिक गरियो.** हटाइयो `temperature`/`top_p`/`max_tokens` GPT-5 का
  नमुनाहरूबाट (`06` `recipe-app` TypeScript, `06` `.dib` .NET — यसले पनि बढाउँछ `MaxOutputTokenCount`
  ताकि तर्कको आउटपुट काटिएर नजाओस्). `06` `js-githubmodels` नमुनाले अब Llama प्रयोग गर्छ, ताकि यसको
  temperature डेमो। `.dib` ले उल्लेख गर्छ कि `Azure.AI.Inference` + Llama मोडेल नै
  देखाउने तरिका हो `Temperature` .NET मा।
- यथावत् राखियो `gpt-4o-mini` / `gpt-5-mini` जहाँ तिनीहरू अझै सही छन्: `tiktoken` टोकन इन्कोडिङ
  सन्दर्भ, मोडेल क्याटलगमा उपलब्धताका सूचीहरू र पाठ ०२ का स्पीच मोडेलहरू (`gpt-4o-transcribe`).
- पाठ २० को (Mistral) र पाठ २१ का (Meta) नमुनाहरूमा `temperature`/`max_tokens` यथावत् राखियो, किनकि तिनीहरू लक्षित छन्
  Mistral/र ती प्यारामिटरहरू समर्थन गर्ने Llama मोडेलहरूलाई।

## [2026-07-06] — सामग्रीको व्यापक आधुनिकीकरण

पाठ्यक्रमलाई २०२६ का लागि सही राख्न व्यापक अद्यावधिक: आधुनिक API हरू, हालका उत्पादन र
मोडेल नामहरू, अद्यावधिक प्रदायक निर्देशन र नयाँ विकासकर्ता-अनुभव उपकरणहरू।

### थपियो

- **Microsoft Agent Framework** पाठमा खण्ड `17-ai-agents` एकल च्याट एजेन्टहरू,
  उपकरणहरू/फङ्सन कलिङ, Azure OpenAI (Microsoft Foundry) कन्फिगरेसन र बहु-एजेन्ट
  कार्यप्रवाह समन्वय समेट्ने (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** अफलाइन / यन्त्रमै चल्ने प्रदायकका रूपमा (Ollama सँगै) पाठ
  `00-course-setup/03-providers.md` र पाठ `19-slm`.
- **निरन्तर एकीकरणका कार्यप्रवाहहरू**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (सक्रिय रूपमा मर्मत गरिने `shared/`
    मोड्युलमा अनिवार्य, पाठ्यक्रमका अन्य भागमा सुझावात्मक), सुझावात्मक ESLint जाँच र pytest कार्य।
  - `.github/workflows/security.yml` — CodeQL विश्लेषण (Python + JavaScript/TypeScript) र
    पुल अनुरोधहरूमा निर्भरता समीक्षा।
- **परीक्षण समूह** अन्तर्गत `tests/` — साझा उपयोगिता मोड्युललाई समेट्ने ४१ pytest परीक्षणहरू।
- **Azure OpenAI → Responses API स्थानान्तरण सीप** अन्तर्गत
  `.github/skills/azure-openai-to-responses/` API स्थानान्तरणलाई मार्गदर्शन गर्न प्रयोग गरियो।

### परिवर्तित

- **Chat Completions API → Responses API** सबै Python र TypeScript च्याट नमुनाहरूमा
  (`client.responses.create(...)` → `response.output_text`), पाठ 04, 06, 07, 11,
  15 र 18 सहित, साथै तिनका README हरूमा।
- **GitHub Models → Microsoft Foundry Models** गद्य, लिङ्कहरू र नमूनाहरूमा। GitHub Models
  जुलाई २०२६ को अन्त्यमा बन्द हुँदैछ; नमूनाहरूले अब Microsoft Foundry मोडेल क्याटलगलाई देखाउँछन् र प्रयोग गर्छन्
  यी `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` वातावरण चरहरू।
- **`.env.copy`, `AGENTS.md`र प्रदायकसम्बन्धी कागजातहरू** Azure OpenAI अब Microsoft Foundry को हिस्सा भएको कुरा देखाउन अद्यावधिक गरिएका छन्
  Microsoft Foundry को र पूर्वनिर्धारित API संस्करण बढाएर `2024-10-21`.
- **TypeScript नमूनाहरू** (पाठहरू ०६, ०७, ०८, ११) पदावनत `@azure/openai`
  बीटा SDK बाट `openai` प्याकेजमा (च्याट एपहरूले Responses API प्रयोग गर्छन्; खोज एपले प्रयोग गर्छ
  embeddings क्लाइन्ट।).
- **.NET नोटबुकहरू** (`dotnet/*.dib`) मानकीकृत गरिएका छन् `Azure.AI.OpenAI` **2.1.0**: पाठहरू ०६ र ०७
  प्रयोग गर्छन् `ChatClient` API, पाठ ०८ ले प्रयोग गर्छ `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)र
  पाठ ०९ ले प्रयोग गर्छ `ImageClient` (`GenerateImage`) प्रयोग गरेर `gpt-image-1`पुरानो
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` बाट `1.0.0-beta.9`.
- **उत्पादनको नामको आधुनिकीकरण**: "Azure AI Studio” / “Azure AI Foundry” → **Microsoft Foundry**
  (पाठहरू १४, १६, १७) र “Bing” → **Microsoft Copilot** (पाठ १२)जहाँ ती नामहरूले जनाउँथे
  हालका उत्पादनहरूलाई।
- **DevContainer** (`.devcontainer/`) अब Pylance, Black, Ruff, ESLint, Prettier र Copilot पठाउँछ
  एक्सटेन्सनहरू, सेभ गर्दा फर्म्याट गर्ने सुविधा सक्षम गर्छ र स्थापना गर्छ `ruff`, `black`, `mypy`र `pytest` त्यसैले CI
  जाँचहरू स्थानीय रूपमा दोहोर्‍याउन सकिन्छ।
- **छवि सिर्जना** (पाठ ०९) सिफारिस गर्छ `gpt-image-1` Azure का लागि (Azure क्याटलगबाट हटाइएको
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** पूरा भएका कामहरू देखाउन अद्यावधिक गरिएको (API स्थानान्तरण, CI,
  DevContainer, परीक्षणहरू) र हालका तथ्यहरू (अनुवादहरू स्वतः तयार पारिन्छन्, यसबाट:
  Azure Co-op Translator; Assistants API को ठाउँ Responses API ले लिएको छ).

### सुधारिएको

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` अब फर्काउँछ
  खाली ठाउँ मात्र भएको इनपुटका लागि खाली स्ट्रिङ, “too short” त्रुटि देखाउनुको सट्टा (यससँग मेल खाने
  `None` अवस्था)। नयाँ परीक्षण सुइटले यो समस्या फेला पारेको र समेटेको छ।
- **पाठ ०९ का छवि नमूनाहरू** — वास्तविक त्रुटिहरू सच्याइएका छन्: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  र अर्को मोड्युललाई छायामा पार्ने एउटा चल `openai` मोड्युललाई।
- **पाठ १५ को RAG नोटबुक** — क्लाइन्ट सेटअप मर्मत गरियो, हटाइएकोलाई प्रतिस्थापन गरियो `DataFrame.append`
  सट्टा `pd.concat`र पुरानो SDK को प्रयोगलाई आधुनिक बनाइयो।
- पदावनत / बन्द गरिएका मोडेल नामहरू (`gpt-3.5-turbo`, `gpt-35-turbo`) ले प्रतिस्थापन गरिएका छन् `gpt-4o-mini`
  सक्रिय नमूनाहरूमा; पाठ १८ का ऐतिहासिक fine-tuning नतिजाहरू सुरक्षित राखेर टिप्पणी थपिएको छ
  पुनर्लेखन गर्नुको सट्टा।

### पदावनत / टिप्पणीहरू

- **Microsoft Foundry Models का नमूनाहरू** जसले प्रयोग गर्छन् `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` र `js-githubmodels` नमूनाहरू तथा पाठहरू १९, २०,
  र २१ — Model Inference API मै छन्, जसले **समर्थन गर्दैन** Responses API लाई। यी
  जानाजानी त्यही SDK मै राखिएका छन्।
- `AzureOpenAI()` अझै उपयुक्त हुने ठाउँमा जानाजानी कायम राखिएको छ (embeddings र छवि सिर्जना),
  किनकि ती कार्यप्रवाहहरू Responses API स्थानान्तरणको भाग होइनन्।
- `text-embedding-ada-002` पहिल्यै गणना गरिएको embedding index तिनमा निर्भर हुने ठाउँमा सन्दर्भहरू राखिएका छन्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->