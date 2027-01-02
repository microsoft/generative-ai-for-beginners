# परिवर्तन लॉग

Generative AI for Beginners पाठ्यक्रम के सभी उल्लेखनीय बदलाव इस फ़ाइल में दर्ज हैं।

यह प्रारूप आधारित है [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)पर। चूँकि यह एक
संस्करणित सॉफ़्टवेयर पैकेज के बजाय शिक्षण पाठ्यक्रम है, इसलिए प्रविष्टियाँ तारीख़ के अनुसार समूहित हैं।

## [2026-12-04] — पाठ 17 के एजेंट विकास को ताज़ा किया गया

### बदला गया

- Microsoft Agent Framework को पाठ 17 का प्राथमिक फ़्रेमवर्क बनाया गया, पुराने
  executor और शोध-परियोजना ट्यूटोरियल की जगह Foundry Models, प्रबंधित एजेंट
  लाइफ़साइकल, टूल अनुमतियाँ, ऑब्ज़र्वेबिलिटी और शिक्षा स्टार्टअप वर्कफ़्लो शामिल किए गए।
- Entra ID, टाइप किए गए टूल
  और स्थायी सत्रों का उपयोग करने वाले पिन किए गए Python 3.11+ नमूने और समकक्ष .NET संस्करण जोड़े; साझा सेटअप मार्गदर्शन और छवियों का वैकल्पिक पाठ अपडेट किया।
- कार्यप्रवाह को फिर से बनाने के लिए जनरेट किए गए अनुवादों और छवि मेटाडेटा को चिह्नित किया गया;
  अनुवादित फ़ाइलें अपरिवर्तित रहीं।

## [2026-11-03] — सेवानिवृत्त Azure AI Inference SDK से माइग्रेशन

### बदला गया

- बीटा `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK को
  [2026-08-26 को सेवानिवृत्त किया गया](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  पाठ 04, 06, 07, 08, 11 और 21 में Microsoft Foundry Models के नमूने (`githubmodels-*` और
  `js-githubmodels`) अब स्थिर `openai` Foundry एंडपॉइंट के विरुद्ध SDK का उपयोग करते हैं: `/openai/v1/` के लिए
  `client.responses.create()` के लिए `gpt-5-mini`, और `client.chat.completions.create()` के लिए
  Llama `temperature` डेमो और पाठ 21 के Llama मॉडल। पाठ 11 का JS टूल-कॉलिंग नमूना अब उपयोग करता है
  Responses API `function_call` / `function_call_output` आइटम।
- `AZURE_INFERENCE_ENDPOINT` अब Foundry संसाधन का आधार URL है
  (`https://<resource-name>.services.ai.azure.com`, कोई `/models` प्रत्यय नहीं); नमूने जोड़ते हैं `/openai/v1/`.
- हटाया गया `azure-ai-inference` से `requirements.txt`, `pyproject.toml`, और डेवलपर कंटेनर
  पर्यावरण से, तथा `@azure-rest/ai-inference` / `@azure/core-auth` रूट और
  `js-githubmodels` `package.json` फ़ाइलों से। Python की `openai` न्यूनतम संस्करण सीमा बढ़ाकर `>=1.66.0` (Responses API).

## [2026-07-16] — सामग्री सत्यापन + पाठ 09 की छवि संपत्तियाँ

### बदला गया

- **पाठ 10 (लो-कोड AI ऐप्स):** दो अप्रचलित `docs.microsoft.com/powerapps/...` Dataverse
  लिंक को मौजूदा लिंक से अपडेट किया `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (सत्यापित लाइव).
- **पाठ 17 (AI एजेंट):** पुराने मॉडल के उदाहरण को आधुनिक बनाया (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) और Agent Framework नमूने में प्लेसहोल्डर परिनियोजन नाम को बदला
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **रूट `README.md`:** गुम `?WT.mc_id=academic-105485-koreyst` ट्रैकिंग ID को जोड़ा
  *Microsoft for Startups* लिंक में।
- **पाठ 09 की छवि संपत्तियाँ** इस मॉडल का उपयोग करके फिर से जनरेट की गईं: `gpt-image` मॉडल: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, और
  `images/startup.png` (संपादन उदाहरण की पहले और/बाद की जोड़ी वास्तविक
  `client.images.edit` कॉल से जनरेट किए गए मास्क के साथ बनाई गई).

### सत्यापित

- पाठ 01, 03, 05, 12, 14 और 16 के README की जाँच की — सभी मौजूदा (सही Microsoft Foundry
  नामकरण और लिंक); किसी बदलाव की आवश्यकता नहीं थी।
- रिपॉज़िटरी की सभी 41 मार्कडाउन फ़ाइलों का पूर्ण सत्यापन चलाया (अनुवादों को छोड़कर) के लिए
  अप्रचलित दस्तावेज़ पथ, `/en-us/` Microsoft लोकेल, पुराने उत्पाद/मॉडल नाम, अनुपलब्ध ट्रैकिंग
  ID और टूटे हुए सापेक्ष लिंक/छवियों के लिए। केवल एक *Microsoft for Startups* ट्रैकिंग-ID की कमी
  कार्रवाई योग्य थी; अन्य सभी फ़्लैग को गलत सकारात्मक पाया गया (स्वतः जनरेट किए गए अनुवाद लिंक,
  टिप्पणी में रखे गए प्लेसहोल्डर और तृतीय-पक्ष `/en/` संरचनात्मक URL).

## [2026-07-15] — पाठ 09 (छवि अनुप्रयोग) GPT Image Models के लिए पुनर्लेखन

### बदला गया

- **पाठ 09 "छवि निर्माण अनुप्रयोग बनाना" को मौजूदा"** मॉडल परिवार के आधार पर फिर से लिखा **`gpt-image`**
  मॉडल परिवार (डिफ़ॉल्ट **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` यह भी सामान्य उपलब्धता में है)करते हुए, और इसकी जगह
  पुरानी DALL·E 2/3 सामग्री रखी। मुख्य सुधार:
  - `gpt-image` मॉडल छवि को **base64 (`b64_json`)**, के रूप में लौटाते हैं, URL के रूप में नहीं। सभी नमूनों को अपडेट किया ताकि वे
    `base64.b64decode(...)` डाउनलोड करने के बजाय `url` का उपयोग करें `requests`.
  - छवि API संस्करण को बढ़ाकर `2025-04-01-preview`.
  - मनगढ़ंत "temperature" अनुभाग को हटाया (छवि मॉडल `temperature`) और
    केवल DALL·E-2 वाली छवि **भिन्नताएँ** सामग्री की जगह **छवि संपादन** (मास्क/इनपेंटिंग) अनुभाग रखा।
  - अपडेट किए `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, दोनों
    असाइनमेंट नोटबुक (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)और .NET `.dib` नोटबुक।

### हटाया गया

- अप्रचलित `python/aoai-app-variation.py` और `python/oai-app-variation.py` नमूने हटाए
  (`images.create_variation` केवल DALL·E-2 के लिए है और इसके द्वारा समर्थित नहीं है `gpt-image`).
- हटाए गए तापमान-तुलना अनुभाग से जुड़ी 4 अनाथ छवि संपत्तियाँ हटाईं
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- अनावश्यक `requests` निर्भरता को पाठ के Python नमूनों और requirements से हटाया

### सत्यापित

- तैनात किए गए `aoai-app.py` मॉडल के विरुद्ध आरंभ से अंत तक चलाया और पुष्टि की कि base64 `gpt-image-1.5` डिकोड
  डिकोड/और सहेजने की प्रक्रिया PNG बनाती है। नोटबुक वैध JSON पाई गईं।

## [2026-07-14] — डिफ़ॉल्ट मॉडल अपडेट + रीजनिंग मॉडल मार्गदर्शन

### बदला गया

- **डिफ़ॉल्ट चैट मॉडल `gpt-4o-mini` → `gpt-5-mini`** पाठ्यक्रम के चलाए जा सकने वाले नमूनों में
  दस्तावेज़ और कॉन्फ़िगरेशन। इसका कारण मॉडल का लाइफ़साइकल स्टेटस था: Microsoft Foundry पर,
  `gpt-4o-mini` (2026-10-01 को सेवानिवृत्त होता है) और पूरा `gpt-4.1` परिवार (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, 2026-10-14 को सेवानिवृत्त होंगे) हैं **बहिष्कृत किए जा रहे**, जबकि **GPT-5 परिवार
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) सामान्य उपलब्धता में है** (2027-02-06 को सेवानिवृत्त होता है). अपडेट किए गए:
  - `.env.copy`, `00-course-setup/03-providers.md` (अनुशंसित परिनियोजन और `az cognitiveservices`
    परिनियोजन कमांड)और पाठ 04, 06, 07 और 15 के README।
  - पाठ 06 के Python नमूने (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) और पाठ 08 की स्क्रिप्ट।
  - TypeScript / पाठ 06, 07 और 11 के JavaScript नमूने, और `.dib` के लिए .NET नोटबुक
    पाठ 06 और 07।
  - पाठ 04, 06, 07 और 11 की असाइनमेंट नोटबुक (कोड सेल), साथ ही `shared/python/api_utils.py`
    docstring उदाहरण।
- **रीजनिंग मॉडल पैरामीटर मार्गदर्शन (नया).** `gpt-5-mini` एक *रीजनिंग* मॉडल है: यह **नहीं**
  समर्थन करता `temperature`/`top_p`, और इसके बजाय उपयोग करता है `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) की जगह `max_tokens`. तदनुसार:
  - हटाया गया `temperature`/`top_p`/`max_tokens` उन नमूनों से जो अब डिफ़ॉल्ट रूप से उपयोग करते हैं `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, पाठ 15 के RAG README से).
  - एक **"रीजनिंग मॉडल उपयोग नहीं करते `temperature`"** नोट पाठ 06 में जोड़ा गया, जिसमें बताया गया है कि
    रीजनिंग मॉडल को निर्देशित किया जाता है **प्रॉम्प्ट इंजीनियरिंग + रीजनिंग नियंत्रणों से** के बजाय
    सैंपलिंग नॉब्स से, जबकि `temperature`/`top_p` गैर-रीजनिंग मॉडल पर मान्य रहते हैं
    (GPT-4.x, Mistral, Llama, Phi, ओपन मॉडल).
- **`gpt-5-mini` फ़ाइन-ट्यूनिंग ट्यूटोरियल में उपयोग नहीं किया गया है (पाठ 18).** GPT-5 केवल समर्थन करता है
  रीइन्फ़ोर्समेंट फ़ाइन-ट्यूनिंग (RFT); पाठ 18 का सुपरवाइज़्ड फ़ाइन-ट्यूनिंग (SFT) वॉकथ्रू उपयोग करता रहता है
  `gpt-4.1-mini`, जो SFT का समर्थन करता है/DPO।
- **तापमान डेमो में Llama मॉडल का उपयोग किया गया है.** शिक्षण जारी रखने के लिए `temperature` (कौन-से रीजनिंग मॉडल
  अस्वीकार करते हैं), एक `Llama-3.3-70B-Instruct` मॉडल का उपयोग Foundry Models एंडपॉइंट के ज़रिए किया जाता है। एक नया
  `AZURE_INFERENCE_CHAT_MODEL` वैरिएबल जोड़ा गया `.env.copy`; पाठ 04 की/06 `githubmodels` नोटबुक और
  का `06` `js-githubmodels` नमूना इसे पढ़ता है (का वैकल्पिक उपयोग करते हुए `Llama-3.3-70B-Instruct`) और अपने
  `temperature`/`top_p`/`max_tokens` डेमो बनाए रखते हैं।
- **JS / GPT-5 के लिए .NET नमूने अपडेट किए गए.** हटाया गया `temperature`/`top_p`/`max_tokens` GPT-5 से
  नमूने (`06` `recipe-app` TypeScript, `06` `.dib` .NET — इससे यह भी बढ़ता है `MaxOutputTokenCount`
  ताकि रीजनिंग आउटपुट छोटा न हो). `06` `js-githubmodels` नमूना अब Llama का उपयोग करता है ताकि उसका
  तापमान डेमो बना रहे। `.dib` नोट करता है कि `Azure.AI.Inference` + Llama मॉडल ही इसका तरीका है
  प्रदर्शित करने का `Temperature` .NET में।
- यथावत `gpt-4o-mini` / `gpt-5-mini` रखे जहाँ वे अब भी सटीक हैं: `tiktoken` टोकन-एन्कोडिंग
  संदर्भ, मॉडल-कैटलॉग उपलब्धता सूचियाँ और पाठ 02 के स्पीच मॉडल (`gpt-4o-transcribe`).
- पाठ 20 के (Mistral) और 21 के (Meta) नमूने उपयोग करते रहते हैं `temperature`/`max_tokens` क्योंकि वे लक्षित करते हैं
  Mistral/Llama मॉडल, जो उन पैरामीटरों का समर्थन करते हैं।

## [2026-07-06] — सामग्री का आधुनिकीकरण और ताज़गी

2026 के लिए पाठ्यक्रम को सटीक बनाए रखने हेतु व्यापक ताज़गी: आधुनिक API, मौजूदा उत्पाद नाम और
मॉडल नाम, अपडेट किया गया प्रदाता मार्गदर्शन और डेवलपर अनुभव के नए टूल।

### जोड़ा गया

- **Microsoft Agent Framework** पाठ में अनुभाग `17-ai-agents` जिसमें एकल चैट एजेंट शामिल हैं,
  टूल/फ़ंक्शन कॉलिंग, Azure OpenAI (Microsoft Foundry) कॉन्फ़िगरेशन और बहु-एजेंट
  वर्कफ़्लो ऑर्केस्ट्रेशन (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** ऑफ़लाइन / डिवाइस पर प्रदाता के रूप में (Ollama के साथ) में
  `00-course-setup/03-providers.md` और पाठ `19-slm`.
- **निरंतर एकीकरण वर्कफ़्लो**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (रखरखाव किए जाने वाले `shared/`
    मॉड्यूल पर लागू; पाठ्यक्रम के बाकी हिस्सों में सलाहकारी), सलाहकारी ESLint जाँच और pytest जॉब।
  - `.github/workflows/security.yml` — CodeQL विश्लेषण (Python + JavaScript/TypeScript) और
    पुल रिक्वेस्ट पर निर्भरता समीक्षा।
- **टेस्ट सूट** के अंतर्गत `tests/` — साझा यूटिलिटी मॉड्यूल को कवर करने वाले 41 pytest टेस्ट।
- **Azure OpenAI → Responses API माइग्रेशन स्किल** के अंतर्गत
  `.github/skills/azure-openai-to-responses/` API माइग्रेशन का मार्गदर्शन करने के लिए उपयोग किया गया।

### बदला गया

- **Chat Completions API → Responses API** सभी Python और TypeScript चैट नमूनों में
  (`client.responses.create(...)` → `response.output_text`), जिनमें पाठ 04, 06, 07, 11,
  15 और 18 तथा उनके README शामिल हैं।
- **GitHub Models → Microsoft Foundry Models** पूरे गद्य, लिंक और नमूनों में। GitHub Models
  जुलाई 2026 के अंत में बंद हो जाएगा; अब नमूने Microsoft Foundry मॉडल कैटलॉग की ओर संकेत करते हैं और इनका उपयोग करते हैं
  उन `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` पर्यावरण चर।
- **`.env.copy`, `AGENTS.md`, और प्रदाता दस्तावेज़** यह दर्शाने के लिए अपडेट किए गए हैं कि Azure OpenAI अब इसका हिस्सा है
  Microsoft Foundry का, और डिफ़ॉल्ट API संस्करण को बढ़ाकर `2024-10-21`.
- **TypeScript नमूने** (पाठ 06, 07, 08, 11) बहिष्कृत `@azure/openai`
  beta SDK से `openai` पैकेज (चैट ऐप्स Responses API का उपयोग करते हैं; खोज ऐप इसका उपयोग करता है
  embeddings क्लाइंट).
- **..NET नोटबुक** (`dotnet/*.dib`) इन्हें मानकीकृत किया गया `Azure.AI.OpenAI` **2.1.0**: पाठ 06 और 07
  इसका उपयोग करते हैं `ChatClient` API, पाठ 08 उपयोग करता है `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), और
  पाठ 09 उपयोग करता है `ImageClient` (`GenerateImage`) के साथ `gpt-image-1`, पुराने को बदलते हुए
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` से `1.0.0-beta.9`.
- **उत्पाद नामों का आधुनिकीकरण**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (पाठ 14, 16, 17) और "Bing" → **Microsoft Copilot** (पाठ 12), जहाँ इनका संदर्भ था
  मौजूदा उत्पादों से।
- **DevContainer** (`.devcontainer/`) अब इसमें Pylance, Black, Ruff, ESLint, Prettier और Copilot शामिल हैं
  एक्सटेंशन, सेव करने पर फ़ॉर्मैटिंग सक्षम करता है, और इंस्टॉल करता है `ruff`, `black`, `mypy`, और `pytest` ताकि CI
  जाँचों को स्थानीय स्तर पर दोहराया जा सके।
- **छवि निर्माण** (पाठ 09) अनुशंसा करता है `gpt-image-1` Azure के लिए (Azure कैटलॉग से हटाए गए
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** पूरे किए गए काम को दर्शाने के लिए अपडेट किया गया (API माइग्रेशन, CI,
  DevContainer, परीक्षण) और वर्तमान तथ्यों को (अनुवाद स्वचालित रूप से तैयार किए जाते हैं
  Azure Co-op Translator द्वारा; Assistants API का स्थान Responses API ने ले लिया है).

### सुधारा गया

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` अब लौटाता है एक
  केवल रिक्त स्थान वाले इनपुट के लिए खाली स्ट्रिंग, बजाय "बहुत छोटा" त्रुटि देने के (इसके अनुरूप
  `None` मामले के). नई परीक्षण सुइट में इसे पाया और शामिल किया गया है।
- **पाठ 09 के छवि नमूने** — वास्तविक बग ठीक किए गए: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  और एक ऐसा वेरिएबल जो छाया डाल रहा था `openai` मॉड्यूल पर।
- **पाठ 15 की RAG नोटबुक** — क्लाइंट सेटअप ठीक किया गया, हटाए गए को इससे बदला गया `DataFrame.append`
  इसके साथ `pd.concat`, और पुराने SDK के उपयोग को आधुनिक बनाया गया।
- बहिष्कृत / सेवानिवृत्त मॉडल नामों को (`gpt-3.5-turbo`, `gpt-35-turbo`) इनसे बदला गया `gpt-4o-mini`
  सक्रिय नमूनों में; पाठ 18 के ऐतिहासिक फ़ाइन-ट्यूनिंग आउटपुट को सुरक्षित रखा गया और उन पर टिप्पणी जोड़ी गई
  बदलने के बजाय।

### बहिष्कृत / नोट्स

- **Microsoft Foundry Models के नमूने** जो उपयोग करते हैं `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK का (`client.complete()`) — `githubmodels-*` और `js-githubmodels` नमूने तथा पाठ 19, 20,
  और 21 — Model Inference API पर ही बने रहते हैं, जो **नहीं** Responses API का समर्थन करते। इन्हें
  जानबूझकर उसी SDK पर रखा गया है।
- `AzureOpenAI()` जहाँ अब भी उपयुक्त हो, वहाँ जानबूझकर बनाए रखा गया है (embeddings और छवि निर्माण),
  क्योंकि ये कार्यप्रवाह Responses API माइग्रेशन का हिस्सा नहीं हैं।
- `text-embedding-ada-002` संदर्भ वहीं रखे गए हैं जहाँ पहले से गणना की गई embedding अनुक्रमणिका उन पर निर्भर करती है।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->