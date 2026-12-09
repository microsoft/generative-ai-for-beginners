# बदल नोंद

Generative AI for Beginners अभ्यासक्रमातील सर्व उल्लेखनीय बदल या फाइलमध्ये नोंदवले आहेत.

स्वरूप आधारित आहे [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)वर. हा
आवृत्ती-नियंत्रित सॉफ्टवेअर पॅकेजऐवजी एक शिकण्याचा अभ्यासक्रम असल्यामुळे, नोंदी तारखेनुसार गटबद्ध केल्या आहेत.

## [2026-12-04] — Lesson 17 एजंट विकासाचे अद्ययावतीकरण

### बदल

- जुने
  executor आणि संशोधन-प्रकल्प ट्युटोरियल्सच्या जागी Foundry Models, व्यवस्थापित एजंट
  जीवनचक्र, टूल परवानग्या, निरीक्षणक्षमता आणि शैक्षणिक स्टार्ट-अप कार्यप्रवाह आणून Microsoft Agent Framework ला Lesson 17 चे प्रमुख फ्रेमवर्क केले.
- Entra ID, टाइप केलेली टूल्स
  आणि जतन केलेली सत्रे वापरणारे, निश्चित आवृत्तीचे Python 3.11+ नमुने आणि समतुल्य .NET नमुना जोडला; सामायिक सेटअप मार्गदर्शन आणि प्रतिमांसाठी पर्यायी मजकूर अद्ययावत केला.
- तयार केलेली भाषांतरे आणि प्रतिमा मेटाडेटा पुन्हा तयार करण्यासाठी वर्कफ्लोमध्ये चिन्हांकित केले;
  भाषांतरित फाइल्स तशाच ठेवल्या.

## [2026-11-03] — निवृत्त Azure AI Inference SDK मधून स्थलांतर

### बदल

- बीटा `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK
  [2026-08-26 रोजी निवृत्त झाले](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Lessons 04, 06, 07, 08, 11 आणि 21 मधील Microsoft Foundry Models नमुने (`githubmodels-*` आणि
  `js-githubmodels`) आता स्थिर `openai` Foundry शी संबंधित SDK वापरतात `/openai/v1/` एंडपॉइंट:
  `client.responses.create()` साठी `gpt-5-mini`आणि `client.chat.completions.create()` साठी
  Llama `temperature` डेमो आणि Lesson 21 मधील Llama मॉडेल्स. Lesson 11 मधील JS टूल-कॉलिंग नमुना आता वापरतो
  Responses API `function_call` / `function_call_output` आयटम.
- `AZURE_INFERENCE_ENDPOINT` आता Foundry संसाधनाचा बेस URL आहे
  (`https://<resource-name>.services.ai.azure.com`नाही `/models` प्रत्यय); नमुने जोडतात `/openai/v1/`.
- काढून टाकले `azure-ai-inference` मधून `requirements.txt`, `pyproject.toml`आणि dev container
  पर्यावरण, आणि `@azure-rest/ai-inference` / `@azure/core-auth` रूट आणि
  `js-githubmodels` `package.json` फाइल्समधून. Python ची किमान आवृत्ती `openai` पर्यंत वाढवली `>=1.66.0` (Responses API).

## [2026-07-16] — सामग्री प्रमाणीकरण + Lesson 09 प्रतिमा मालमत्ता

### बदल

- **Lesson 10 (लो-कोड AI ॲप्स):** निवृत्त झालेल्या दोन `docs.microsoft.com/powerapps/...` Dataverse
  लिंक्स अद्ययावत करून सध्याच्या `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (पडताळलेल्या सक्रिय लिंक्स दिल्या).
- **Lesson 17 (AI एजंट्स):** कालबाह्य मॉडेलचे उदाहरण आणि (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) Agent Framework नमुन्यातील प्लेसहोल्डर डिप्लॉयमेंट नाव अद्ययावत केले
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **रूट `README.md`:** गहाळ असलेला `?WT.mc_id=academic-105485-koreyst` ट्रॅकिंग ID जोडला
  *Microsoft for Startups* लिंकमध्ये.
- **Lesson 09 मधील प्रतिमा मालमत्ता** या मॉडेलचा वापर करून पुन्हा तयार केल्या `gpt-image` मॉडेल: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`आणि
  `images/startup.png` (संपादन उदाहरणातील आधीची प्रतिमा/आणि नंतरची प्रतिमा प्रत्यक्ष
  `client.images.edit` कॉलद्वारे तयार केलेल्या मास्कचा वापर करून बनवली).

### पडताळले

- Lessons 01, 03, 05, 12, 14 आणि 16 साठीच्या README फाइल्स तपासल्या — सर्व अद्ययावत आहेत (Microsoft Foundry चे योग्य
  नामकरण आणि लिंक्स); बदलांची गरज नाही.
- रेपॉमधील सर्व 41 Markdown फाइल्सचे पूर्ण प्रमाणीकरण केले (भाषांतरे वगळून) यासाठी
  कालबाह्य दस्तऐवज पथ, `/en-us/` Microsoft लोकेल्स, कालबाह्य उत्पादन/मॉडेल नावे, गहाळ ट्रॅकिंग
  IDs आणि तुटलेल्या सापेक्ष लिंक्स/आणि प्रतिमा. फक्त एकच *Microsoft for Startups* ट्रॅकिंग ID मधील त्रुटी
  सुधारणीय होती; इतर सर्व सूचना खोट्या सकारात्मक असल्याचे निश्चित झाले (स्वयंचलितपणे तयार झालेल्या भाषांतर लिंक्स,
  टिप्पणी केलेले प्लेसहोल्डर्स आणि तृतीय-पक्षाचे `/en/` रचनात्मक URLs).

## [2026-07-15] — Lesson 09 (प्रतिमा ॲप्लिकेशन्स) GPT Image Models साठी पुनर्लेखन

### बदल

- **Lesson 09 "Building Image Generation Applications" चे पुनर्लेखन केले"** सध्याच्या **`gpt-image`**
  मॉडेल कुटुंबाभोवती (डीफॉल्ट **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` तसेच GA), आणि
  जुनी DALL·E 2/3 सामग्री बदलली. महत्त्वाच्या दुरुस्त्या:
  - `gpt-image` मॉडेल्स प्रतिमा याप्रमाणे परत करतात **base64 (`b64_json`)**, URL म्हणून नाही. सर्व नमुने अद्ययावत करून
    `base64.b64decode(...)` डाउनलोड करण्याऐवजी `url` वापरले `requests`.
  - प्रतिमा API आवृत्ती वाढवली `2025-04-01-preview`.
  - बनावट "temperature" विभाग बदलला (प्रतिमा मॉडेल्स `temperature`) आणि
    फक्त DALL·E-2 साठीचा प्रतिमा **रूपांतर** मजकूर बदलून **प्रतिमा संपादन** (मास्क/इनपेंटिंग) विभाग केला.
  - अद्ययावत केले `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, दोन्ही
    असाइनमेंट नोटबुक्स (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)आणि .NET `.dib` नोटबुक.

### काढून टाकले

- कालबाह्य `python/aoai-app-variation.py` आणि `python/oai-app-variation.py` नमुने हटवले
  (`images.create_variation` हे फक्त DALL·E-2 साठीचे आणि असमर्थित आहे `gpt-image`).
- काढून टाकलेल्या temperature-तुलना विभागाशी संबंधित 4 अनाथ प्रतिमा मालमत्ता हटवल्या
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- अनावश्यक `requests` Lesson च्या Python नमुन्यांमधून आणि requirements मधून अवलंबित्व काढून टाकले.

### पडताळले

- तैनात केलेल्या `aoai-app.py` मॉडेलच्या विरुद्ध सुरुवातीपासून शेवटपर्यंत चाचणी चालवली आणि base64 `gpt-image-1.5` डिकोड
  आणि/जतन करण्याच्या प्रक्रियेतून PNG तयार होत असल्याची खात्री केली. नोटबुक्स वैध JSON असल्याची खात्री केली.

## [2026-07-14] — डीफॉल्ट मॉडेल अद्ययावतीकरण + Reasoning मॉडेल मार्गदर्शन

### बदल

- **डीफॉल्ट चॅट मॉडेल `gpt-4o-mini` → `gpt-5-mini`** अभ्यासक्रमातील चालवता येणाऱ्या नमुन्यांमध्ये,
  दस्तऐवजांमध्ये आणि कॉन्फिगरेशनमध्ये. मॉडेलच्या जीवनचक्राच्या स्थितीमुळे हा बदल केला: Microsoft Foundry मध्ये,
  `gpt-4o-mini` (2026-10-01 रोजी निवृत्त होईल) आणि संपूर्ण `gpt-4.1` कुटुंब (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, 2026-10-14 रोजी निवृत्त होतील) तर **निवृत्त होत आहेत**, आणि **GPT-5 कुटुंब
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) सर्वसाधारण उपलब्धतेत आहे** (2027-02-06 रोजी निवृत्त होईल). अद्ययावत केले:
  - `.env.copy`, `00-course-setup/03-providers.md` (शिफारस केलेले डिप्लॉयमेंट आणि `az cognitiveservices`
    डिप्लॉय कमांड्स)आणि Lessons 04, 06, 07 आणि 15 साठीच्या README फाइल्स.
  - Lesson 06 मधील Python नमुने (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) आणि Lesson 08 मधील स्क्रिप्ट्स.
  - TypeScript / Lessons 06, 07 आणि 11 मधील JavaScript नमुने आणि `.dib` साठीचे .NET नोटबुक्स
    Lessons 06 आणि 07.
  - Lessons 04, 06, 07 आणि 11 मधील असाइनमेंट नोटबुक्स (कोड सेल्स)तसेच `shared/python/api_utils.py`
    डॉकस्ट्रिंगमधील उदाहरणे.
- **Reasoning मॉडेल पॅरामीटर मार्गदर्शन (नवीन).** `gpt-5-mini` एक *reasoning* मॉडेल आहे: ते **समर्थन करत**
  नाही `temperature`/`top_p`आणि वापरते `max_completion_tokens` (chat completions) /
  `max_output_tokens` (ऐवजी Responses API) वापरते `max_tokens`. त्यानुसार:
  - काढून टाकले `temperature`/`top_p`/`max_tokens` आता डीफॉल्टनुसार वापरल्या जाणाऱ्या नमुन्यांमधून `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`आणि Lesson 15 RAG README मधून).
  - जोडली **"Reasoning मॉडेल्स वापरत नाहीत `temperature`"** ही टीप Lesson 06 मध्ये, ज्यात स्पष्ट केले आहे की
    reasoning मॉडेल्सना दिशा दिली जाते **prompt engineering + reasoning controls वापरून** याऐवजी
    sampling knobs; मात्र `temperature`/`top_p` non-reasoning मॉडेल्सवर वैध राहतात
    (GPT-4.x, Mistral, Llama, Phi, open models).
- **`gpt-5-mini` fine-tuning ट्युटोरियलमध्ये वापरले जात नाही (Lesson 18).** फक्त reinforcement fine-tuning ला समर्थन देते
  RFT (; Lesson 18 मधील supervised fine-tuning)SFT (विषयावरील मार्गदर्शकात) कायम ठेवले
  `gpt-4.1-mini`, जे SFT ला समर्थन देते/DPO.
- **Temperature डेमोमध्ये Llama मॉडेल वापरले.** शिकवण्यासाठी `temperature` (reasoning मॉडेल्स
  काय नाकारतात)हे दाखवण्यासाठी `Llama-3.3-70B-Instruct` Foundry Models एंडपॉइंटद्वारे मॉडेल वापरले. एक नवीन
  `AZURE_INFERENCE_CHAT_MODEL` व्हेरिएबल जोडले `.env.copy`; Lesson 04 मधील/06 `githubmodels` नोटबुक्स आणि
  हा `06` `js-githubmodels` नमुना वाचतो (यावर परत जात `Llama-3.3-70B-Instruct`) आणि त्यांचे
  `temperature`/`top_p`/`max_tokens` डेमो कायम ठेवतो.
- **JS / GPT-5 साठी .NET नमुने अद्ययावत केले.** काढून टाकले `temperature`/`top_p`/`max_tokens` GPT-5
  नमुन्यांमधून (`06` `recipe-app` TypeScript, `06` `.dib` .NET — ज्यामुळे हे देखील वाढते `MaxOutputTokenCount`
  म्हणून reasoning आउटपुट अपूर्ण राहत नाही). `06` `js-githubmodels` नमुन्यात आता Llama वापरले आहे, जेणेकरून त्याचा
  temperature डेमो कायम राहील. .NET मधील `.dib` नोंदी सांगतात की `Azure.AI.Inference` + Llama मॉडेल हा योग्य मार्ग आहे
  दाखवण्यासाठी `Temperature` .NET मध्ये.
- जसेच्या तसे ठेवले `gpt-4o-mini` / `gpt-5-mini` जेथे ते अजूनही अचूक आहेत: `tiktoken` टोकन-एन्कोडिंग
  संदर्भ, मॉडेल-कॅटलॉगमधील उपलब्धता याद्या आणि Lesson 02 मधील स्पीच मॉडेल्स (`gpt-4o-transcribe`).
- Lesson 20 मधील (Mistral) आणि Lesson 21 मधील (Meta) नमुने कायम ठेवतात `temperature`/`max_tokens` कारण ते लक्ष्य करतात
  Mistral/आणि Llama मॉडेल्स, जे त्या पॅरामीटर्सना समर्थन देतात.

## [2026-07-06] — सामग्री आधुनिकीकरणाचे अद्ययावतीकरण

2026 साठी अभ्यासक्रम अचूक ठेवण्याकरिता व्यापक अद्ययावतीकरण: आधुनिक APIs, सध्याची उत्पादन आणि
मॉडेल नावे, अद्ययावत प्रदाता मार्गदर्शन आणि विकासक-अनुभवासाठीची नवीन साधने.

### जोडले

- **Microsoft Agent Framework** Lesson मधील विभाग `17-ai-agents` एकल चॅट एजंट्स,
  टूल्स,/फंक्शन कॉलिंग, Azure OpenAI (Microsoft Foundry) कॉन्फिगरेशन आणि बहु-एजंट
  वर्कफ्लो ऑर्केस्ट्रेशन यांचा समावेश. (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** ऑफलाइन / डिव्हाइसवरील प्रदाता म्हणून दस्तऐवजीकरण केले (Ollama सोबत) मध्ये
  `00-course-setup/03-providers.md` आणि Lesson `19-slm`.
- **सतत एकत्रीकरण वर्कफ्लोज**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (देखभाल केलेल्या `shared/`
    मॉड्यूलवर सक्तीचे; अभ्यासक्रमातील उर्वरित भागासाठी सल्लागार स्वरूपात), सल्लागार ESLint तपासणी आणि pytest जॉब.
  - `.github/workflows/security.yml` — CodeQL विश्लेषण (Python + JavaScript/TypeScript) आणि
    पुल रिक्वेस्ट्सवरील अवलंबित्व पुनरावलोकन.
- **चाचणी संच** अंतर्गत `tests/` — सामायिक युटिलिटी मॉड्यूलसाठी 41 pytest चाचण्या.
- **Azure OpenAI → Responses API स्थलांतर कौशल्य** अंतर्गत
  `.github/skills/azure-openai-to-responses/` API स्थलांतरासाठी मार्गदर्शन करण्यासाठी वापरले.

### बदल

- **Chat Completions API → Responses API** सर्व Python आणि TypeScript चॅट नमुन्यांमध्ये
  (`client.responses.create(...)` → `response.output_text`), Lessons 04, 06, 07, 11 यांसह,
  15 आणि 18 तसेच त्यांच्या README फाइल्समध्ये.
- **GitHub Models → Microsoft Foundry Models** गद्य, दुवे आणि नमुन्यांमध्ये. GitHub Models
  जुलै २०२६ च्या अखेरीस बंद होईल; नमुने आता Microsoft Foundry मॉडेल कॅटलॉगकडे निर्देशित करतात आणि वापरतात
  ही `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` पर्यावरण चल.
- **`.env.copy`, `AGENTS.md`, आणि प्रदाता दस्तऐवज** Azure OpenAI आता Microsoft Foundry चा भाग आहे हे दर्शवण्यासाठी अद्ययावत केले आहेत
  आणि डीफॉल्ट API आवृत्ती वाढवून `2024-10-21`.
- **TypeScript नमुने** (धडे 06, 07, 08, 11) नापसंत केलेल्या `@azure/openai`
  बीटा SDK वरून `openai` पॅकेजमध्ये स्थलांतरित केले (चॅट अॅप्स Responses API वापरतात; शोध अॅप वापरते
  embeddings क्लायंट).
- **..NET नोटबुक्स** (`dotnet/*.dib`) यांचे मानकीकरण केले `Azure.AI.OpenAI` **2.1.0**: धडे 06 आणि 07
  वापरतात `ChatClient` API, धडा 08 वापरतो `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)आणि
  धडा 09 वापरतो `ImageClient` (`GenerateImage`) यासह `gpt-image-1`, जुन्या
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` ऐवजी `1.0.0-beta.9`.
- **उत्पादनांच्या नावांचे आधुनिकीकरण**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (धडे 14, 16, 17) आणि "Bing" → **Microsoft Copilot** (धडा 12), जिथे या नावांचा संदर्भ
  सध्याच्या उत्पादनांना होता.
- **DevContainer** (`.devcontainer/`) आता Pylance, Black, Ruff, ESLint, Prettier आणि Copilot पुरवतो
  एक्स्टेंशन्स, सेव्ह करताना फॉरमॅटिंग सक्षम करतो आणि इंस्टॉल करतो `ruff`, `black`, `mypy`, आणि `pytest` त्यामुळे CI
  तपासण्या स्थानिक पातळीवर पुन्हा करता येतात.
- **प्रतिमा निर्मिती** (धडा 09) शिफारस करतो `gpt-image-1` Azure साठी (Azure कॅटलॉगमधून काढून टाकले
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** पूर्ण झालेले काम दर्शवण्यासाठी अद्ययावत केले (API स्थलांतर, CI,
  DevContainer, चाचण्या) आणि सध्याची तथ्ये (भाषांतरे आपोआप तयार केली जातात
  Azure Co-op Translator द्वारे; Assistants API ची जागा Responses API ने घेतली आहे).

### दुरुस्त केले

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` आता परत करतो
  फक्त व्हाइटस्पेस असलेल्या इनपुटसाठी रिकामी स्ट्रिंग, "खूप लहान" त्रुटी देण्याऐवजी (याच्याशी सुसंगत
  `None` प्रकरण). नवीन चाचणी संचाद्वारे ही समस्या शोधून तिचा समावेश करण्यात आला.
- **धडा 09 मधील प्रतिमा नमुने** — प्रत्यक्षातील चुका दुरुस्त केल्या: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  आणि `openai` मॉड्यूलला झाकून टाकणारा एक चल.
- **धडा 15 ची RAG नोटबुक** — क्लायंट सेटअप दुरुस्त केला, काढून टाकलेले बदलले `DataFrame.append`
  यासह `pd.concat`, आणि जुन्या SDK चा वापर आधुनिक केला.
- नापसंत केलेली / निवृत्त मॉडेल नावे (`gpt-3.5-turbo`, `gpt-35-turbo`) यांनी बदलली `gpt-4o-mini`
  सक्रिय नमुन्यांमध्ये; धडा 18 मधील ऐतिहासिक फाइन-ट्यूनिंग आउटपुट जतन करून त्यांवर नोंद जोडली
  पुन्हा लिहिण्याऐवजी.

### नापसंत केलेल्या / नोंदी

- **Microsoft Foundry Models चे नमुने** जे वापरतात `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` आणि `js-githubmodels` नमुने आणि धडे 19, 20,
  आणि 21 — Model Inference API वरच आहेत, जी **समर्थन करत नाही** Responses API ला. हे नमुने
  जाणीवपूर्वक त्याच SDK वर ठेवले आहेत.
- `AzureOpenAI()` अजूनही योग्य ठिकाणी याचा वापर जाणीवपूर्वक कायम ठेवला आहे (embeddings आणि प्रतिमा निर्मिती),
  कारण हे वर्कफ्लो Responses API स्थलांतराचा भाग नाहीत.
- `text-embedding-ada-002` पूर्वगणित embedding index ज्यांच्यावर अवलंबून आहे, ते संदर्भ कायम ठेवले आहेत.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->