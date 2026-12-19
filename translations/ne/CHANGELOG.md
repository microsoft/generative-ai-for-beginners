# परिवर्तन इतिहास

Generative AI for Beginners पाठ्यक्रममा भएका सबै उल्लेखनीय परिवर्तनहरू यस फाइलमा अभिलेख गरिएको छ।

यो ढाँचा आधारित छ [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)। यो
संस्करणयुक्त सफ्टवेयर प्याकेज नभई सिकाइ पाठ्यक्रम भएकाले, प्रविष्टिहरू मितिअनुसार समूहबद्ध गरिएका छन्।

## [2026-12-04] — पाठ 17 एजेन्ट विकासको अद्यावधिक

### परिवर्तनहरू

- पाठ 17 को प्राथमिक फ्रेमवर्कका रूपमा Microsoft Agent Framework बनाइयो र पुरानो
  executor तथा research-project ट्युटोरियलहरूको सट्टा Foundry Models, व्यवस्थित एजेन्ट
  जीवनचक्र, उपकरण अनुमतिहरू, अवलोकनीयता र शिक्षा स्टार्टअप कार्यप्रवाह समावेश गरियो।
- Entra ID, टाइप गरिएका उपकरणहरू
  र सुरक्षित गरिएका सत्रहरू प्रयोग गर्ने पिन गरिएका Python 3.11+ नमुनाहरू र समकक्ष .NET संस्करण थपियो; साझा सेटअप निर्देशन र छविका वैकल्पिक पाठ अद्यावधिक गरियो।
- स्वचालित अनुवाद र छवि मेटाडेटालाई कार्यप्रवाहबाट पुनः सिर्जना गर्नुपर्ने भनेर चिन्ह लगाइयो;
  अनुवादित फाइलहरू अपरिवर्तित राखिए।

## [2026-11-03] — हटाइएको Azure AI Inference SDK को प्रयोग बन्द

### परिवर्तनहरू

- बेटा `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK लाई
  [2026-08-26 मा हटाइयो](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  पाठ 04, 06, 07, 08, 11 र 21 का Microsoft Foundry Models नमुनाहरू (`githubmodels-*` र
  `js-githubmodels`) अब स्थिर `openai` SDK लाई Foundry `/openai/v1/` एन्डपोइन्टसँग प्रयोग गर्छन्:
  `client.responses.create()` का लागि `gpt-5-mini`, र `client.chat.completions.create()` का लागि
  Llama `temperature` डेमोहरू र पाठ 21 का Llama मोडेलहरू। पाठ 11 को JS टुल-कॉलिङ नमुनाले अब
  Responses API `function_call` / `function_call_output` आइटमहरू प्रयोग गर्छ।
- `AZURE_INFERENCE_ENDPOINT` अब Foundry स्रोतको आधार URL हो
  (`https://<resource-name>.services.ai.azure.com`, कुनै `/models` suffix)छैन; नमुनाहरूले थप्छन् `/openai/v1/`.
- हटाइयो `azure-ai-inference` बाट `requirements.txt`, `pyproject.toml`र dev container
  वातावरण, र `@azure-rest/ai-inference` / `@azure/core-auth` मूल रूटबाट
  `js-githubmodels` `package.json` फाइलहरू। Python को न्यूनतम संस्करण `openai` सम्म बढाइयो `>=1.66.0` (Responses API).

## [2026-07-16] — सामग्री प्रमाणीकरण + पाठ 09 का छवि सम्पत्तिहरू

### परिवर्तनहरू

- **पाठ 10 का (कम-कोड AI एपहरू):** दुईवटा हटाइएका `docs.microsoft.com/powerapps/...` Dataverse
  लिङ्कहरू हालका लिङ्कहरूमा अद्यावधिक गरिए `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (प्रत्यक्ष रूपमा प्रमाणित).
- **पाठ 17 का (AI एजेन्टहरू):** पुरानो मोडेलको उदाहरणलाई आधुनिक बनाइयो (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) र Agent Framework नमुनामा रहेको प्लेसहोल्डर डिप्लोयमेन्ट नाम अद्यावधिक गरियो
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **रूटमा `README.md`:** छुटेको `?WT.mc_id=academic-105485-koreyst` ट्र्याकिङ ID
  *Microsoft for Startups* लिङ्कमा थपियो।
- **पाठ 09 का छवि सम्पत्तिहरू** यस मोडेल प्रयोग गरी पुनः सिर्जना गरियो: `gpt-image` मोडेल: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`र
  `images/startup.png` (सम्पादन उदाहरणको पहिले र/पछिको जोडी वास्तविक
  `client.images.edit` कलबाट सिर्जना गरिएको मास्क प्रयोग गरी बनाइयो).

### प्रमाणीकरण गरियो

- पाठ 01, 03, 05, 12, 14 र 16 का README हरू जाँच गरियो — सबै अद्यावधिक छन् (Microsoft Foundry का सही
  नाम र लिङ्कहरू); कुनै परिवर्तन आवश्यक थिएन।
- रिपोजिटरीभित्रका सबै 41 Markdown फाइलहरूको पूर्ण प्रमाणीकरण चलाइयो (अनुवादहरू समावेश नगरी) का लागि
  हटाइएका कागजात पथहरू, `/en-us/` Microsoft लोकेलहरू, पुराना उत्पादन/मोडेल नामहरू, छुटेका ट्र्याकिङ
  ID र बिग्रेका सापेक्ष लिङ्कहरू/छविहरू। केवल एउटा *Microsoft for Startups* ट्र्याकिङ-ID को कमी
  कारबाही गर्नुपर्ने विषय थियो; अन्य सबै चेतावनी गलत सकारात्मक भएको पुष्टि गरियो (स्वचालित रूपमा सिर्जना गरिएका अनुवाद लिङ्कहरू,
  टिप्पणी गरेर निष्क्रिय बनाइएका प्लेसहोल्डरहरू र तेस्रो-पक्षका `/en/` संरचनात्मक URL हरू).

## [2026-07-15] — पाठ 09 (छवि अनुप्रयोगहरू) GPT Image Models का लागि पुनर्लेखन

### परिवर्तनहरू

- **पाठ 09 "छवि निर्माण अनुप्रयोगहरू बनाउने"** हालको **`gpt-image`**
  मोडेल परिवार (पूर्वनिर्धारित **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` सामान्य उपलब्धता पनि)अनुसार पुनर्लेखन गरियो, र
  पुरानो DALL·E 2/3 सामग्री प्रतिस्थापन गरियो। मुख्य सुधारहरू:
  - `gpt-image` मोडेलहरूले छवि यस रूपमा फर्काउँछन् **base64 (`b64_json`)**, URL का रूपमा होइन। सबै नमुनाहरू अद्यावधिक गरी
    `base64.b64decode(...)` डाउनलोड गर्नुको सट्टा `url` सहित `requests`.
  - छवि API संस्करण बढाइयो `2025-04-01-preview`.
  - बनावटी "temperature" खण्ड हटाइयो (छवि मोडेलहरूले लिँदैनन् `temperature`) र
    DALL·E-2-मात्रका छवि **भेरिएसनहरू** सामग्रीलाई **छवि सम्पादन** (मास्क/इनपेन्टिङ) खण्डले प्रतिस्थापन गर्‍यो।
  - अद्यावधिक गरियो `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, दुवै
    असाइनमेन्ट नोटबुकहरू (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), र .NET `.dib` नोटबुक।

### हटाइयो

- पुरानो `python/aoai-app-variation.py` र `python/oai-app-variation.py` नमुनाहरू मेटाइयो
  (`images.create_variation` DALL·E-2-मात्रको हो र यसले समर्थन गर्दैन `gpt-image`).
- हटाइएको temperature-तुलना खण्डसँग सम्बन्धित 4 वटा अनाथ छवि सम्पत्तिहरू मेटाइयो
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- अनावश्यक `requests` निर्भरता पाठका Python नमुना र requirements बाट हटाइयो।

### प्रमाणीकरण गरियो

- चलाइयो `aoai-app.py` डिप्लोय गरिएको `gpt-image-1.5` मोडेलसँग अन्त्यदेखि अन्त्यसम्म परीक्षण गरी base64
  डिकोड/र सुरक्षित गर्ने प्रक्रियाले PNG बनाउने पुष्टि गरियो। नोटबुकहरू वैध JSON भएको पुष्टि गरियो।

## [2026-07-14] — पूर्वनिर्धारित मोडेल अद्यावधिक + तर्क गर्ने मोडेलसम्बन्धी निर्देशन

### परिवर्तनहरू

- **पूर्वनिर्धारित च्याट मोडेल `gpt-4o-mini` → `gpt-5-mini`** पाठ्यक्रमका चलाउन मिल्ने नमुनाहरूमा,
  कागजातहरू र कन्फिगरेसनमा। यो मोडेलको जीवनचक्र अवस्थाका कारण गरिएको हो: Microsoft Foundry मा,
  `gpt-4o-mini` (2026-10-01 मा हटाइन्छ) र सम्पूर्ण `gpt-4.1` परिवार (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`2026-10-14 मा हटाइन्छ) छन् **बहिष्कृत हुँदै**, जबकि **GPT-5 परिवार
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) सामान्य उपलब्ध छ** (2027-02-06 मा हटाइन्छ)। अद्यावधिक गरिएका:
  - `.env.copy`, `00-course-setup/03-providers.md` (सिफारिस गरिएका डिप्लोयमेन्ट र `az cognitiveservices`
    डिप्लोय आदेशहरू)र पाठ 04, 06, 07 र 15 का README हरू।
  - पाठ 06 का Python नमुनाहरू (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) र पाठ 08 का स्क्रिप्टहरू।
  - TypeScript / पाठ 06, 07 र 11 का JavaScript नमुनाहरू, साथै `.dib` का .NET नोटबुकहरू
    पाठ 06 र 07।
  - पाठ 04, 06, 07 र 11 का असाइनमेन्ट नोटबुकहरू (कोड सेलहरू)र `shared/python/api_utils.py`
    docstring उदाहरणहरू।
- **तर्क गर्ने मोडेलका प्यारामिटरसम्बन्धी निर्देशन (नयाँ).** `gpt-5-mini` एउटा *तर्क गर्ने* मोडेल हो: यसले **समर्थन गर्दैन**
  र समर्थन गर्छ `temperature`/`top_p`, र प्रयोग गर्छ `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) को सट्टा `max_tokens`। त्यसअनुसार:
  - हटाइयो `temperature`/`top_p`/`max_tokens` बाट, जुन अब पूर्वनिर्धारित रूपमा प्रयोग गर्छन् `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, पाठ 15 को RAG README).
  - थपियो **"तर्क गर्ने मोडेलहरूले प्रयोग गर्दैनन् `temperature`"** भन्ने टिप्पणी पाठ 06 मा राखियो, जसमा व्याख्या गरिएको छ कि
    तर्क गर्ने मोडेलहरूलाई निर्देशन दिन **prompt engineering + reasoning controls** प्रयोग गरिन्छ,
    sampling knobs को सट्टा; जबकि `temperature`/`top_p` तर्क नगर्ने मोडेलहरूमा अझै पनि मान्य छन्
    (GPT-4.x, Mistral, Llama, Phi, खुला मोडेलहरू).
- **`gpt-5-mini` fine-tuning ट्युटोरियलमा प्रयोग गरिएको छैन (पाठ 18).** GPT-5 ले मात्र समर्थन गर्छ
  reinforcement fine-tuning (RFT); पाठ 18 को supervised fine-tuning (SFT) सम्बन्धी चरणबद्ध अभ्यासमा यथावत् राखिएको छ
  `gpt-4.1-mini`, जसले SFT समर्थन गर्छ/DPO।
- **Temperature डेमोहरूले Llama मोडेल प्रयोग गर्छन्.** शिक्षणका लागि `temperature` (तर्क गर्ने मोडेलहरूले कुन कुरा
  अस्वीकार गर्छन्)भन्ने देखाउन, `Llama-3.3-70B-Instruct` Foundry Models एन्डपोइन्टमार्फत मोडेल प्रयोग गरिन्छ। नयाँ
  `AZURE_INFERENCE_CHAT_MODEL` चर थपियो `.env.copy`; पाठ 04 का/06 `githubmodels` नोटबुकहरू र
  त्यस `06` `js-githubmodels` नमुनाले यसलाई पढ्छ (को सट्टा प्रयोग गरी `Llama-3.3-70B-Instruct`) आफ्ना
  `temperature`/`top_p`/`max_tokens` डेमोहरू कायम राख्छन्।
- **JS / GPT-5 का लागि .NET नमुनाहरू अद्यावधिक गरियो.** हटाइयो `temperature`/`top_p`/`max_tokens` GPT-5 का
  नमुनाहरूबाट (`06` `recipe-app` TypeScript, `06` `.dib` .NET — जसले `MaxOutputTokenCount`
  तर्कसम्बन्धी आउटपुट काटिन नदिन)पनि बढाउँछ। `06` `js-githubmodels` नमुनाले अब Llama प्रयोग गर्छ, ताकि यसको
  temperature डेमो कायम रहोस्। `.dib` टिप्पणीले बताउँछ कि `Azure.AI.Inference` + Llama मोडेल .NET मा
  देखाउने `Temperature` तरिका हो।
- जस्ताको तस्तै राखियो `gpt-4o-mini` / `gpt-5-mini` जहाँ ती अझै सही छन्: `tiktoken` टोकन इन्कोडिङसम्बन्धी
  सन्दर्भहरू, मोडेल क्याटलगमा उपलब्ध मोडेलहरूको सूची र पाठ 02 का speech models (`gpt-4o-transcribe`).
- पाठ 20 का (Mistral) र 21 का (Meta) नमुनाहरूले `temperature`/`max_tokens` कायम राख्छन्, किनकि ती लक्षित छन्
  Mistral/Llama मोडेलहरूका लागि, जसले ती प्यारामिटरहरू समर्थन गर्छन्।

## [2026-07-06] — सामग्रीको व्यापक आधुनिकीकरण

2026 का लागि पाठ्यक्रमलाई सही र अद्यावधिक राख्ने व्यापक सुधार: आधुनिक API हरू, हालका उत्पादन र
मोडेलका नामहरू, अद्यावधिक गरिएको प्रदायकसम्बन्धी निर्देशन र विकासकर्ताको अनुभव सुधार्ने नयाँ उपकरणहरू।

### थपियो

- **Microsoft Agent Framework** पाठ `17-ai-agents` मा खण्ड, जसमा एकल च्याट एजेन्टहरू,
  उपकरणहरू/function calling, Azure OpenAI (Microsoft Foundry) कन्फिगरेसन र बहु-एजेन्ट
  कार्यप्रवाह सञ्चालन समावेश छन् (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** अफलाइन / यन्त्रमै चल्ने प्रदायकका रूपमा (Ollama सँगै) यसमा
  `00-course-setup/03-providers.md` र पाठ `19-slm`.
- **निरन्तर एकीकरण कार्यप्रवाहहरू**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (सम्बन्धित नियमहरू अनुरक्षित `shared/`
    मोड्युलमा अनिवार्य छन् र पाठ्यक्रमका अन्य भागमा सुझावका रूपमा लागू हुन्छन्); ESLint जाँच सुझावका रूपमा र pytest कार्य पनि थपियो।
  - `.github/workflows/security.yml` — CodeQL विश्लेषण (Python + JavaScript/TypeScript) र
    पुल अनुरोधहरूमा निर्भरता समीक्षा।
- **परीक्षण समूह** अन्तर्गत `tests/` — साझा उपयोगिता मोड्युललाई समेट्ने 41 वटा pytest परीक्षण।
- **Azure OpenAI → Responses API माइग्रेसन सीप** अन्तर्गत
  `.github/skills/azure-openai-to-responses/` API माइग्रेसनलाई मार्गदर्शन गर्न प्रयोग गरियो।

### परिवर्तनहरू

- **Chat Completions API → Responses API** सबै Python र TypeScript च्याट नमुनाहरूमा
  (`client.responses.create(...)` → `response.output_text`), पाठ 04, 06, 07, 11 लगायत
  15 र 18, साथै तिनका README हरू।
- **GitHub Models → Microsoft Foundry Models** गद्य, लिङ्कहरू र नमुनाहरूभरि। GitHub Models
  जुलाई २०२६ को अन्त्यमा सेवा बन्द हुँदैछ; अब नमुनाहरू Microsoft Foundry मोडेल सूचीमा निर्देशित छन् र प्रयोग गर्छन्
  यी `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` पर्यावरणीय चरहरू।
- **`.env.copy`, `AGENTS.md`, र प्रदायकका कागजातहरू** Azure OpenAI अब Microsoft Foundry को हिस्सा भएको कुरा झल्काउन अद्यावधिक गरिएका छन्
  Microsoft Foundry को, र पूर्वनिर्धारित API संस्करण बढाएर `2024-10-21`.
- **TypeScript नमुनाहरू** (पाठ ०६, ०७, ०८, ११) बहिष्कृत `@azure/openai`
  बीटा SDK बाट `openai` प्याकेजमा स्थानान्तरण गरिएका छन् (च्याट एपहरूले Responses API प्रयोग गर्छन्; खोज एपले प्रयोग गर्छ
  embeddings क्लाइन्ट).
- **..NET नोटबुकहरू** (`dotnet/*.dib`) मानकीकृत गरिएका छन् `Azure.AI.OpenAI` **2.1.0**: पाठ ०६ र ०७
  प्रयोग गर्छन् `ChatClient` API, पाठ ०८ ले प्रयोग गर्छ `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), र
  पाठ ०९ ले प्रयोग गर्छ `ImageClient` (`GenerateImage`) सहित `gpt-image-1`, पुरानो हटाउँदै
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` बाट `1.0.0-beta.9`.
- **उत्पादनको नाम आधुनिकीकरण**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (पाठ १४, १६, १७) र "Bing" → **Microsoft Copilot** (पाठ १२), जहाँ ती शब्दहरूले
  हालका उत्पादनहरूलाई जनाउँथे।
- **DevContainer** (`.devcontainer/`) अब Pylance, Black, Ruff, ESLint, Prettier, र Copilot पठाउँछ
  एक्सटेन्सनहरू, सेभ गर्दा ढाँचा मिलाउने सुविधा सक्षम गर्छ, र स्थापना गर्छ `ruff`, `black`, `mypy`, र `pytest` त्यसैले CI
  जाँचहरू स्थानीय रूपमा दोहोर्‍याउन सकिन्छ।
- **छवि सिर्जना** (पाठ ०९) सिफारिस गर्छ `gpt-image-1` Azure का लागि (Azure सूचीबाट हटाइएका
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** पूरा भएका कामहरू झल्काउन अद्यावधिक गरिएका छन् (API स्थानान्तरण, CI,
  DevContainer, परीक्षणहरू) र हालका तथ्यहरू (अनुवादहरू Azure Co-op Translator द्वारा स्वतः तयार गरिन्छन्; Assistants API को ठाउँ Responses API ले लिएको छ
  Responses API ले प्रतिस्थापन गरेको छ).

### सुधार गरिएका समस्याहरू

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` अब फर्काउँछ
  खाली स्ट्रिङ, खाली ठाउँ मात्र भएको इनपुटका लागि "धेरै छोटो" त्रुटि दिनुको सट्टा (सँग मेल खाने
  `None` अवस्था)। नयाँ परीक्षण सुइटले यो समस्या पत्ता लगाई समेटेको छ।
- **पाठ ०९ का छवि नमुनाहरू** — वास्तविक त्रुटिहरू सच्याइएका छन्: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  र एउटा भेरिएबलले छायामा पारेको `openai` मोड्युल।
- **पाठ १५ को RAG नोटबुक** — क्लाइन्ट सेटअप मर्मत गरियो, हटाइएको कुरालाई प्रतिस्थापन गरियो `DataFrame.append`
  यसले `pd.concat`र पुरानो SDK को प्रयोगलाई आधुनिकीकरण गरियो।
- बहिष्कृत / सेवा निवृत्त मोडेल नामहरू (`gpt-3.5-turbo`, `gpt-35-turbo`) ले प्रतिस्थापन गरिएका छन् `gpt-4o-mini`
  सक्रिय नमुनाहरूमा; पाठ १८ का ऐतिहासिक fine-tuning नतिजाहरू सुरक्षित राखी तिनमा टिप्पणी थपिएको छ
  पुनर्लेखन गर्नुको सट्टा।

### बहिष्कृत / टिप्पणीहरू

- **Microsoft Foundry Models का नमुनाहरू** जसले प्रयोग गर्छन् `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — ती `githubmodels-*` र `js-githubmodels` नमुनाहरू र पाठ १९, २०,
  र २१ अझै Model Inference API मै छन्, जसले **गर्दैन** Responses API लाई समर्थन। यी नमुनाहरू
  जानाजानी त्यही SDK मै राखिएका छन्।
- `AzureOpenAI()` अझै उपयुक्त भएका ठाउँमा जानाजानी राखिएको छ (embeddings र छवि सिर्जना),
  किनभने ती कार्यप्रवाहहरू Responses API स्थानान्तरणको भाग होइनन्।
- `text-embedding-ada-002` पूर्वगणना गरिएको embedding अनुक्रमणिका तिनमा निर्भर हुने ठाउँमा सन्दर्भहरू राखिएका छन्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->