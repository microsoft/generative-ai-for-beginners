# परिवर्तन सूची

Generative AI for Beginners पाठ्यक्रम के सभी उल्लेखनीय बदलाव इस फ़ाइल में दर्ज हैं।

यह प्रारूप आधारित है [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)पर। चूँकि यह एक
संस्करणबद्ध सॉफ़्टवेयर पैकेज के बजाय शिक्षण पाठ्यक्रम है, इसलिए प्रविष्टियाँ तारीख के अनुसार समूहित हैं।

## [2026-12-04] — पाठ 17 के एजेंट विकास को अद्यतन किया

### बदलाव

- Microsoft Agent Framework को पाठ 17 का प्राथमिक फ्रेमवर्क बनाया और पुराने
  executor और शोध-परियोजना ट्यूटोरियल की जगह Foundry Models, प्रबंधित एजेंट
  जीवनचक्र, टूल अनुमतियाँ, ऑब्ज़र्वेबिलिटी और शिक्षा स्टार्टअप वर्कफ़्लो शामिल किए।
- निर्धारित संस्करण वाले Python 3.11+ नमूने और Entra ID, टाइप्ड टूल
  और स्थायी सेशन का उपयोग करने वाला समकक्ष .NET नमूना जोड़ा; साझा सेटअप मार्गदर्शन और छवियों का वैकल्पिक पाठ अद्यतन किया।
- जनरेट किए गए अनुवादों और छवि मेटाडेटा को वर्कफ़्लो से दोबारा जनरेट करने के लिए चिह्नित किया;
  अनुवादित फ़ाइलें अपरिवर्तित हैं।

## [2026-11-03] — बंद किए गए Azure AI Inference SDK से माइग्रेशन

### बदलाव

- बीटा `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK को
  [2026-08-26 को बंद कर दिया गया](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  पाठ 04, 06, 07, 08, 11 और 21 में Microsoft Foundry Models के नमूने (`githubmodels-*` और
  `js-githubmodels`) अब स्थिर `openai` SDK का उपयोग Foundry `/openai/v1/` एंडपॉइंट पर करते हैं:
  `client.responses.create()` का उपयोग `gpt-5-mini`के लिए, और `client.chat.completions.create()` का उपयोग
  Llama `temperature` डेमो और पाठ 21 के Llama मॉडल के लिए होता है। पाठ 11 का JS टूल-कॉलिंग नमूना अब
  Responses API `function_call` / `function_call_output` आइटम का उपयोग करता है।
- `AZURE_INFERENCE_ENDPOINT` अब Foundry संसाधन का आधार URL है
  (`https://<resource-name>.services.ai.azure.com`, बिना `/models` प्रत्यय के); नमूने अंत में जोड़ते हैं `/openai/v1/`.
- हटाया `azure-ai-inference` को `requirements.txt`, `pyproject.toml`से, और dev container
  वातावरण से, तथा `@azure-rest/ai-inference` / `@azure/core-auth` को रूट और
  `js-githubmodels` `package.json` फ़ाइलों से। Python के `openai` का न्यूनतम संस्करण बढ़ाकर किया `>=1.66.0` (Responses API).

## [2026-07-16] — सामग्री सत्यापन और पाठ 09 की छवि परिसंपत्तियाँ

### बदलाव

- **पाठ 10 (लो-कोड AI ऐप्स):** दो बंद किए गए `docs.microsoft.com/powerapps/...` Dataverse
  लिंक अद्यतन करके वर्तमान लिंक से बदले `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (चालू होने की पुष्टि की गई).
- **पाठ 17 (AI एजेंट):** एक पुराने मॉडल उदाहरण को अद्यतन किया (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) और Agent Framework नमूने में प्लेसहोल्डर डिप्लॉयमेंट नाम बदला
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **रूट `README.md`:** गायब `?WT.mc_id=academic-105485-koreyst` ट्रैकिंग ID को
  *Microsoft for Startups* लिंक में जोड़ा।
- **पाठ 09 की छवि परिसंपत्तियाँ** दोबारा जनरेट की गईं इस `gpt-image` मॉडल से: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, और
  `images/startup.png` (एडिटिंग उदाहरण की पहले/बाद की जोड़ी एक वास्तविक
  `client.images.edit` कॉल से जनरेट किए गए मास्क का उपयोग करके बनाई गई).

### सत्यापित

- पाठ 01, 03, 05, 12, 14 और 16 के README की जाँच की — सभी अद्यतन हैं (सही Microsoft Foundry
  नाम और लिंक); किसी बदलाव की आवश्यकता नहीं थी।
- रिपॉज़िटरी की सभी 41 markdown फ़ाइलों का पूर्ण सत्यापन किया (अनुवाद शामिल नहीं) ताकि जाँचे जा सकें
  अप्रचलित दस्तावेज़ पथ, `/en-us/` Microsoft लोकेल, पुराने उत्पाद/मॉडल नाम, गायब ट्रैकिंग
  ID और टूटे हुए सापेक्ष लिंक/छवियाँ। केवल एक *Microsoft for Startups* ट्रैकिंग ID की कमी पर
  कार्रवाई आवश्यक थी; अन्य सभी संकेत गलत निकले (स्वतः जनरेट किए गए अनुवाद लिंक,
  टिप्पणी में रखे प्लेसहोल्डर और तृतीय-पक्ष `/en/` संरचनात्मक URL).

## [2026-07-15] — पाठ 09 (छवि अनुप्रयोग) GPT Image Models के लिए पुनर्लेखन

### बदलाव

- **पाठ 09 "Building Image Generation Applications" को फिर से लिखा** वर्तमान **`gpt-image`**
  मॉडल परिवार के आधार पर (डिफ़ॉल्ट **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` भी सामान्य उपलब्धता में), और पुराने
  DALL·E 2/3 की सामग्री को बदला। मुख्य सुधार:
  - `gpt-image` मॉडल छवि लौटाते हैं इस रूप में **base64 (`b64_json`)**, URL के रूप में नहीं। सभी नमूने अद्यतन किए ताकि
    `base64.b64decode(...)` का उपयोग हो, बजाय इसे डाउनलोड करने के: `url` इसके साथ `requests`.
  - छवि API का संस्करण बढ़ाकर किया `2025-04-01-preview`.
  - मनगढ़ंत "temperature" अनुभाग को बदला (छवि मॉडल स्वीकार नहीं करते `temperature`) और
    केवल DALL·E-2 के लिए छवि **विविधताओं** की सामग्री को एक **छवि संपादन** (मास्क/इनपेंटिंग) अनुभाग से बदला।
  - अद्यतन किए `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, दोनों
    असाइनमेंट नोटबुक (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), और .NET `.dib` नोटबुक।

### हटाया गया

- अप्रचलित `python/aoai-app-variation.py` और `python/oai-app-variation.py` नमूने हटाए
  (`images.create_variation` केवल DALL·E-2 के लिए है और इसके द्वारा समर्थित नहीं है: `gpt-image`).
- हटाए गए temperature तुलना अनुभाग से जुड़ी 4 अनाथ छवि परिसंपत्तियाँ हटाईं
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- अनावश्यक `requests` निर्भरता को पाठ के Python नमूनों और आवश्यकताओं से हटाया।

### सत्यापित

- चलाया `aoai-app.py` शुरू से अंत तक एक डिप्लॉय किए गए `gpt-image-1.5` मॉडल पर और पुष्टि की कि base64
  डिकोड/सेव प्रवाह PNG बनाता है। नोटबुक के मान्य JSON होने की पुष्टि की।

## [2026-07-14] — डिफ़ॉल्ट मॉडल अद्यतन और रीजनिंग मॉडल मार्गदर्शन

### बदलाव

- **डिफ़ॉल्ट चैट मॉडल `gpt-4o-mini` → `gpt-5-mini`** पूरे पाठ्यक्रम के चलने योग्य नमूनों,
  दस्तावेज़ों और कॉन्फ़िगरेशन में। यह मॉडल जीवनचक्र की स्थिति के कारण किया गया: Microsoft Foundry पर,
  `gpt-4o-mini` (2026-10-01 को बंद होता है) और पूरा `gpt-4.1` परिवार (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, 2026-10-14 को बंद होगा) हैं **अप्रचलित किए जा रहे**, जबकि **GPT-5 परिवार
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) सामान्य रूप से उपलब्ध है** (2027-02-06 को बंद होता है)। अद्यतन किए गए:
  - `.env.copy`, `00-course-setup/03-providers.md` (अनुशंसित डिप्लॉयमेंट और `az cognitiveservices`
    डिप्लॉय कमांड), और पाठ 04, 06, 07 और 15 के README।
  - पाठ 06 के Python नमूने (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) और पाठ 08 की स्क्रिप्ट।
  - TypeScript / JavaScript नमूने पाठ 06, 07 और 11 में, और `.dib` .NET नोटबुक
    पाठ 06 और 07 के लिए।
  - पाठ 04, 06, 07 और 11 की असाइनमेंट नोटबुक (कोड सेल), साथ ही `shared/python/api_utils.py`
    docstring उदाहरण।
- **रीजनिंग मॉडल पैरामीटर मार्गदर्शन (नया).** `gpt-5-mini` एक *रीजनिंग* मॉडल है: यह **नहीं**
  समर्थन करता `temperature`/`top_p`का, और उपयोग करता है `max_completion_tokens` (चैट कंप्लीशन) /
  `max_output_tokens` (Responses API) का, इसके बजाय `max_tokens`। तदनुसार:
  - हटाया `temperature`/`top_p`/`max_tokens` उन नमूनों से जो अब डिफ़ॉल्ट रूप से उपयोग करते हैं `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, पाठ 15 का RAG README).
  - एक जोड़ा **"रीजनिंग मॉडल उपयोग नहीं करते `temperature`"** नोट पाठ 06 में, जो समझाता है कि
    रीजनिंग मॉडल निर्देशित होते हैं **प्रॉम्प्ट इंजीनियरिंग + रीजनिंग नियंत्रणों** से, न कि
    सैंपलिंग विकल्पों से, जबकि `temperature`/`top_p` गैर-रीजनिंग मॉडल पर मान्य रहते हैं
    (GPT-4.x, Mistral, Llama, Phi, ओपन मॉडल).
- **`gpt-5-mini` का उपयोग फ़ाइन-ट्यूनिंग ट्यूटोरियल में नहीं होता (पाठ 18).** GPT-5 केवल समर्थन करता है
  रिइन्फोर्समेंट फ़ाइन-ट्यूनिंग (RFT)का; पाठ 18 की सुपरवाइज़्ड फ़ाइन-ट्यूनिंग (SFT) वॉकथ्रू में रखा गया है
  `gpt-4.1-mini`, जो SFT/DPO का समर्थन करता है।
- **Temperature डेमो Llama मॉडल का उपयोग करते हैं।** सिखाना जारी रखने के लिए `temperature` (जिसे रीजनिंग मॉडल
  अस्वीकार करते हैं), एक `Llama-3.3-70B-Instruct` मॉडल Foundry Models एंडपॉइंट के माध्यम से उपयोग किया जाता है। एक नया
  `AZURE_INFERENCE_CHAT_MODEL` चर जोड़ा गया `.env.copy`में; पाठ 04 की/06 `githubmodels` नोटबुक और
  का `06` `js-githubmodels` नमूना इसे पढ़ते हैं (वैकल्पिक रूप से उपयोग करते हुए `Llama-3.3-70B-Instruct`) और अपने
  `temperature`/`top_p`/`max_tokens` डेमो बनाए रखते हैं।
- **JS / .NET नमूने GPT-5 के लिए अद्यतन किए गए।** हटाया `temperature`/`top_p`/`max_tokens` को GPT-5
  नमूनों से (`06` `recipe-app` TypeScript, `06` `.dib` .NET - जो इसे भी बढ़ाता है `MaxOutputTokenCount`
  ताकि रीजनिंग आउटपुट कटे नहीं)। `06` `js-githubmodels` नमूना अब Llama का उपयोग करता है ताकि अपना
  temperature डेमो बनाए रखे। `.dib` में बताया गया है कि `Azure.AI.Inference` + एक Llama मॉडल का उपयोग तरीका है
  प्रदर्शित करने का `Temperature` को .NET में।
- छोड़ा `gpt-4o-mini` / `gpt-5-mini` को उन जगहों पर जहाँ वे अब भी सही हैं: `tiktoken` टोकन-एन्कोडिंग
  संदर्भ, मॉडल कैटलॉग की उपलब्धता सूचियाँ और पाठ 02 के स्पीच मॉडल (`gpt-4o-transcribe`).
- पाठ 20 के (Mistral) और 21 के (Meta) नमूनों में रखा गया है `temperature`/`max_tokens` क्योंकि वे लक्षित करते हैं
  Mistral/Llama मॉडल को, जो उन पैरामीटर का समर्थन करते हैं।

## [2026-07-06] — सामग्री आधुनिकीकरण अद्यतन

2026 के लिए पाठ्यक्रम को सही बनाए रखने हेतु व्यापक अद्यतन: आधुनिक API, वर्तमान उत्पाद नाम और
मॉडल नाम, अद्यतन प्रदाता मार्गदर्शन और डेवलपर अनुभव के नए टूल।

### जोड़ा गया

- **Microsoft Agent Framework** अनुभाग पाठ में `17-ai-agents` जिसमें एकल चैट एजेंट,
  टूल/फ़ंक्शन कॉलिंग, Azure OpenAI (Microsoft Foundry) कॉन्फ़िगरेशन और मल्टी-एजेंट
  वर्कफ़्लो ऑर्केस्ट्रेशन शामिल हैं (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** को ऑफ़लाइन / ऑन-डिवाइस प्रदाता के रूप में दस्तावेज़ित किया (Ollama के साथ) इसमें
  `00-course-setup/03-providers.md` और पाठ में `19-slm`.
- **सतत एकीकरण वर्कफ़्लो**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (अनिवार्य रूप से लागू किया गया अनुरक्षित `shared/`
    मॉड्यूल पर, बाकी पाठ्यक्रम में परामर्शात्मक), एक परामर्शात्मक ESLint जाँच और एक pytest जॉब।
  - `.github/workflows/security.yml` — CodeQL विश्लेषण (Python + JavaScript/TypeScript) और
    पुल अनुरोधों पर निर्भरता समीक्षा।
- **टेस्ट सूट** इसके अंतर्गत `tests/` — साझा यूटिलिटी मॉड्यूल को कवर करने वाले 41 pytest टेस्ट।
- **Azure OpenAI → Responses API माइग्रेशन स्किल** इसके अंतर्गत
  `.github/skills/azure-openai-to-responses/` जिसका उपयोग API माइग्रेशन के मार्गदर्शन के लिए किया गया।

### बदलाव

- **Chat Completions API → Responses API** सभी Python और TypeScript चैट नमूनों में
  (`client.responses.create(...)` → `response.output_text`), जिनमें पाठ 04, 06, 07, 11,
  15 और 18 तथा उनके README शामिल हैं।
- **GitHub Models → Microsoft Foundry Models** गद्य, लिंक और नमूनों में। GitHub Models
  जुलाई 2026 के अंत में बंद हो जाएगा; नमूने अब Microsoft Foundry मॉडल कैटलॉग की ओर संकेत करते हैं और उपयोग करते हैं
  इन `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` पर्यावरण चरों का।
- **`.env.copy`, `AGENTS.md`, और प्रदाता दस्तावेज़** यह दर्शाने के लिए अपडेट किए गए कि Azure OpenAI अब Microsoft Foundry का हिस्सा है
  का और डिफ़ॉल्ट API संस्करण बढ़ाकर `2024-10-21`.
- **TypeScript नमूने** (पाठ 06, 07, 08, 11) अप्रचलित `@azure/openai`
  बीटा SDK से `openai` पैकेज में (चैट ऐप Responses API का उपयोग करते हैं; खोज ऐप उपयोग करता है
  embeddings क्लाइंट).
- **.NET नोटबुक** (`dotnet/*.dib`) मानकीकृत किए गए `Azure.AI.OpenAI` **2.1.0**: पाठ 06 और 07
  उपयोग करते हैं `ChatClient` API, `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), और
  पाठ 09 उपयोग करता है `ImageClient` (`GenerateImage`) के साथ `gpt-image-1`, पुराने संस्करण को प्रतिस्थापित करते हुए
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` से `1.0.0-beta.9`.
- **उत्पाद-नामों का आधुनिकीकरण**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (पाठ 14, 16, 17) और "Bing" → **Microsoft Copilot** (पाठ 12), जहाँ वे वर्तमान
  उत्पादों का संदर्भ देते थे।
- **DevContainer** (`.devcontainer/`) अब Pylance, Black, Ruff, ESLint, Prettier और Copilot के साथ आता है
  एक्सटेंशन, format-on-save सक्षम करता है और इंस्टॉल करता है `ruff`, `black`, `mypy`, और `pytest` ताकि CI
  जाँचों को स्थानीय रूप से दोहराया जा सके।
- **छवि निर्माण** (पाठ 09) सुझाता है `gpt-image-1` Azure के लिए (Azure कैटलॉग से हटाया गया
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** पूरे किए गए काम को दर्शाने के लिए अपडेट किया गया (API माइग्रेशन, CI,
  DevContainer, परीक्षण) और वर्तमान तथ्यों के साथ (अनुवाद स्वचालित रूप से इसके द्वारा तैयार किए जाते हैं
  Azure Co-op Translator; Assistants API का स्थान Responses API ने ले लिया है).

### ठीक किया गया

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` अब एक
  केवल खाली स्थान वाले इनपुट के लिए "बहुत छोटा" त्रुटि देने के बजाय खाली स्ट्रिंग लौटाता है (इस
  `None` मामले के अनुरूप)। नई परीक्षण-सुइट में इसकी जाँच की गई और इसे कवर किया गया है।
- **पाठ 09 के छवि नमूने** — वास्तविक बग ठीक किए गए: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  और एक ऐसा वेरिएबल जो इस `openai` मॉड्यूल को छिपा रहा था।
- **पाठ 15 की RAG नोटबुक** — क्लाइंट सेटअप ठीक किया गया, हटाए गए `DataFrame.append`
  को बदलने के लिए `pd.concat`का उपयोग किया गया, और पुराने SDK के उपयोग को आधुनिक बनाया गया।
- अप्रचलित / सेवानिवृत्त मॉडल नाम (`gpt-3.5-turbo`, `gpt-35-turbo`) से बदल दिए गए `gpt-4o-mini`
  सक्रिय नमूनों में; पाठ 18 के ऐतिहासिक fine-tuning आउटपुट को सुरक्षित रखा गया और उन पर टिप्पणी जोड़ी गई
  फिर से लिखने के बजाय।

### अप्रचलित / नोट्स

- **Microsoft Foundry Models के नमूने** जो इस `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK का उपयोग करते हैं (`client.complete()`) — वे `githubmodels-*` और `js-githubmodels` नमूने तथा पाठ 19, 20,
  और 21 — Model Inference API पर ही बने हुए हैं, जो **नहीं** Responses API का समर्थन करता है। इन्हें
  जानबूझकर उसी SDK पर रखा गया है।
- `AzureOpenAI()` जहाँ अब भी उपयुक्त हो, उसे जानबूझकर बनाए रखा गया है (embeddings और छवि निर्माण),
  क्योंकि ये वर्कफ़्लो Responses API माइग्रेशन का हिस्सा नहीं हैं।
- `text-embedding-ada-002` संदर्भ वहीं बनाए रखे गए हैं जहाँ कोई पूर्व-गणना किया हुआ embedding index उन पर निर्भर करता है।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->