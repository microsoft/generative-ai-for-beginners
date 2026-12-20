# बदलांची नोंद

Generative AI for Beginners अभ्यासक्रमातील सर्व उल्लेखनीय बदल या फाइलमध्ये नोंदवले आहेत.

हा स्वरूप यावर आधारित आहे [बदलांची नोंद ठेवा](https://keepachangelog.com/en/1.1.0/). हा आवृत्ती क्रमांक असलेला
सॉफ्टवेअर पॅकेज नसून शिक्षण-अभ्यासक्रम असल्यामुळे, नोंदी तारखेनुसार गटबद्ध केल्या आहेत.

## [2026-12-04] — धडा 17 मधील एजंट विकासाचे अद्ययावतीकरण

### बदल

- धडा 17 साठी Microsoft Agent Framework हे मुख्य फ्रेमवर्क केले; जुन्या
  executor आणि संशोधन-प्रकल्प ट्यूटोरियल्सच्या जागी Foundry Models, व्यवस्थापित एजंट
  जीवनचक्र, टूल परवानग्या, निरीक्षणक्षमता आणि शिक्षण स्टार्टअप कार्यप्रवाह समाविष्ट केला.
- Entra ID, टाइप केलेली टूल्स
  आणि जतन केलेली सत्रे वापरणारे निश्चित आवृत्तीचे Python 3.11+ नमुने आणि समतुल्य .NET नमुना जोडला; सामायिक सेटअप मार्गदर्शन आणि प्रतिमांसाठी पर्यायी मजकूर अद्ययावत केला.
- तयार केलेली भाषांतरे आणि प्रतिमा मेटाडेटा कार्यप्रवाहाद्वारे पुन्हा तयार करण्यासाठी चिन्हांकित केले;
  भाषांतरित फाइल्समध्ये बदल केलेला नाही.

## [2026-11-03] — निवृत्त Azure AI Inference SDK मधून स्थलांतर

### बदल

- बीटा `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK निवृत्त झाले
  [2026-08-26 रोजी निवृत्त झाले](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  धडे 04, 06, 07, 08, 11 आणि 21 मधील Microsoft Foundry Models नमुने (`githubmodels-*` आणि
  `js-githubmodels`) आता स्थिर `openai` SDK वापरून Foundry `/openai/v1/` एंडपॉइंटशी जोडले जातात:
  `client.responses.create()` साठी `gpt-5-mini`, आणि `client.chat.completions.create()` यासाठी
  Llama `temperature` डेमो आणि धडा 21 मधील Llama मॉडेल. धडा 11 मधील JS टूल-कॉलिंग नमुना आता वापरतो
  Responses API `function_call` / `function_call_output` आयटम.
- `AZURE_INFERENCE_ENDPOINT` आता Foundry संसाधनाचा बेस URL आहे
  (`https://<resource-name>.services.ai.azure.com`, प्रत्यय `/models` नाही); नमुने जोडतात `/openai/v1/`.
- काढून टाकले `azure-ai-inference` मधून `requirements.txt`, `pyproject.toml`, तसेच डेव्ह कंटेनर
  पर्यावरणातून, आणि `@azure-rest/ai-inference` / `@azure/core-auth` रूटमधून आणि
  `js-githubmodels` `package.json` फाइल्समधून. Python ची किमान आवृत्ती वाढवून `openai` केली `>=1.66.0` (Responses API).

## [2026-07-16] — सामग्री पडताळणी + धडा 09 प्रतिमा मालमत्ता

### बदल

- **धडा 10 (लो-कोड AI अॅप्स):** निवृत्त झालेले दोन `docs.microsoft.com/powerapps/...` Dataverse
  दुवे सध्याच्या `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (कार्यरत असल्याची पडताळणी केलेल्या).
- **धडा 17 (AI एजंट):** कालबाह्य मॉडेलचे उदाहरण आणि Agent Framework नमुन्यातील प्लेसहोल्डर डिप्लॉयमेंट नाव अद्ययावत केले (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) आणि Agent Framework नमुन्यातील प्लेसहोल्डर डिप्लॉयमेंट नाव
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **रूट `README.md`:** गहाळ असलेला `?WT.mc_id=academic-105485-koreyst` ट्रॅकिंग ID जोडला
  *Microsoft for Startups* दुव्याला.
- **धडा 09 मधील प्रतिमा मालमत्ता** पुन्हा तयार केल्या `gpt-image` मॉडेल वापरून: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, आणि
  `images/startup.png` (संपादनाच्या उदाहरणातील आधीची/आणि नंतरची प्रतिमा प्रत्यक्ष
  `client.images.edit` तयार केलेला मास्क वापरून कॉल करून तयार केली).

### पडताळणी

- धडे 01, 03, 05, 12, 14 आणि 16 साठी README तपासल्या — सर्व अद्ययावत (Microsoft Foundry ची योग्य
  नामकरण पद्धत आणि दुवे); कोणतेही बदल आवश्यक नाहीत.
- रिपॉझिटरीतील सर्व 41 markdown फाइल्सची पूर्ण पडताळणी केली (भाषांतरे वगळून) यासाठी
  कालबाह्य दस्तऐवज पथ, `/en-us/` Microsoft लोकेल्स, कालबाह्य उत्पादन/मॉडेल नावे, गहाळ ट्रॅकिंग
  ID आणि तुटलेले सापेक्ष दुवे/प्रतिमांबाबत. फक्त एक *Microsoft for Startups* ट्रॅकिंग-ID मधील त्रुटीवर
  कारवाई आवश्यक होती; इतर सर्व सूचनांची चुकीचे सकारात्मक परिणाम म्हणून खात्री झाली (स्वयंचलितपणे तयार केलेले भाषांतर दुवे,
  टिप्पणी केलेले प्लेसहोल्डर आणि तृतीय-पक्ष `/en/` रचनात्मक URL).

## [2026-07-15] — धडा 09 (प्रतिमा अनुप्रयोग) GPT Image Models साठी पुनर्लेखन

### बदल

- **धडा 09 "प्रतिमा निर्मिती अनुप्रयोग तयार करणे"** सध्याच्या **`gpt-image`**
  मॉडेल कुटुंबाभोवती (डीफॉल्ट **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` तसेच सर्वसाधारण उपलब्धता)सह; याऐवजी
  जुनी DALL·E 2/3 सामग्री. मुख्य दुरुस्त्या:
  - `gpt-image` मॉडेल प्रतिमा याप्रमाणे परत करतात **base64 (`b64_json`)**, URL म्हणून नाही. सर्व नमुने अद्ययावत केले
    `base64.b64decode(...)` डाउनलोड करण्याऐवजी `url` यासह `requests`.
  - प्रतिमा API आवृत्ती वाढवून केली `2025-04-01-preview`.
  - बनावट "temperature" विभाग काढून टाकला (प्रतिमा मॉडेलमध्ये नसते `temperature`) आणि
    फक्त DALL·E-2 साठी असलेली प्रतिमा **व्हेरिएशन्स** सामग्रीच्या जागी **प्रतिमा संपादन** (मास्क/इनपेंटिंग) विभाग समाविष्ट केला.
  - अद्ययावत केले `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, दोन्ही
    असाइनमेंट नोटबुक्स (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), आणि .NET `.dib` नोटबुक.

### काढले

- जुने `python/aoai-app-variation.py` आणि `python/oai-app-variation.py` नमुने हटवले
  (`images.create_variation` फक्त DALL·E-2 साठीचे आहे आणि त्याला समर्थन नाही `gpt-image`).
- काढून टाकलेल्या तापमान-तुलना विभागाशी संबंधित 4 अनाथ प्रतिमा मालमत्ता हटवल्या
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- अनावश्यक `requests` अवलंबित्व धड्याच्या Python नमुन्यांमधून आणि requirements मधून काढले.

### पडताळणी

- चालवले `aoai-app.py` तैनात केलेल्या मॉडेलविरुद्ध एंड-टू-एंड चाचणी केली आणि base64 `gpt-image-1.5` डिकोड
  करून जतन करण्याच्या प्रक्रियेतून PNG तयार होत असल्याची खात्री केली. नोटबुक वैध JSON असल्याची पुष्टी केली./करून जतन करण्याच्या प्रक्रियेतून PNG तयार होत असल्याची खात्री केली. नोटबुक वैध JSON असल्याची पुष्टी केली.

## [2026-07-14] — डीफॉल्ट मॉडेल अद्ययावत करणे + रीझनिंग मॉडेल मार्गदर्शन

### बदल

- **डीफॉल्ट चॅट मॉडेल `gpt-4o-mini` → `gpt-5-mini`** अभ्यासक्रमातील चालवता येणाऱ्या नमुन्यांमध्ये,
  दस्तऐवज आणि कॉन्फिगरेशनमध्ये बदलले. मॉडेलच्या जीवनचक्र स्थितीमुळे हा बदल केला: Microsoft Foundry मध्ये,
  `gpt-4o-mini` (2026-10-01 रोजी निवृत्त होईल) आणि संपूर्ण `gpt-4.1` कुटुंब (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, 2026-10-14 रोजी निवृत्त होईल) आहेत **निवृत्त होत असताना**, तर **GPT-5 कुटुंब
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) सर्वसाधारणपणे उपलब्ध आहे** (2027-02-06 रोजी निवृत्त होईल). अद्ययावत केले:
  - `.env.copy`, `00-course-setup/03-providers.md` (शिफारस केलेली डिप्लॉयमेंट आणि `az cognitiveservices`
    डिप्लॉय कमांड्स), तसेच धडे 04, 06, 07 आणि 15 च्या README.
  - धडा 06 मधील Python नमुने (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) आणि धडा 08 मधील स्क्रिप्ट्स.
  - TypeScript / धडे 06, 07 आणि 11 मधील JavaScript नमुने, तसेच `.dib` धडे 06 आणि 07 साठीची .NET नोटबुक्स.
    धडे 06 आणि 07.
  - धडे 04, 06, 07 आणि 11 मधील असाइनमेंट नोटबुक्स (कोड सेल्स)आणि `shared/python/api_utils.py`
    डॉकस्ट्रिंग उदाहरणे.
- **रीझनिंग मॉडेल पॅरामीटरसंबंधी मार्गदर्शन (नवीन).** `gpt-5-mini` हे एक *रीझनिंग* मॉडेल आहे: ते **समर्थन करत**
  नाही `temperature`/`top_p`, आणि त्याऐवजी वापरते `max_completion_tokens` (चॅट कम्प्लिशन्स) /
  `max_output_tokens` (Responses API) ऐवजी `max_tokens`. त्यानुसार:
  - काढले `temperature`/`top_p`/`max_tokens` आता डीफॉल्ट म्हणून वापरल्या जाणाऱ्या नमुन्यांमधून `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, धडा 15 च्या RAG README मधून).
  - जोडली **"रीझनिंग मॉडेल्स वापरत नाहीत `temperature`"** अशी टिप धडा 06 मध्ये, ज्यात स्पष्ट केले आहे की
    रीझनिंग मॉडेल्सना दिशा दिली जाते **प्रॉम्प्ट इंजिनिअरिंग + रीझनिंग नियंत्रणांद्वारे** याऐवजी
    सॅम्पलिंग नॉब्स, तर `temperature`/`top_p` नॉन-रीझनिंग मॉडेल्ससाठी वैध राहतात
    (GPT-4.x, Mistral, Llama, Phi, ओपन मॉडेल्स).
- **`gpt-5-mini` फाइन-ट्यूनिंग ट्यूटोरियलसाठी वापरले जात नाही (धडा 18).** फक्त GPT-5 समर्थन देते
  रीइन्फोर्समेंट फाइन-ट्यूनिंगला (RFT); धडा 18 मधील सुपरवाइज्ड फाइन-ट्यूनिंग (SFT) वॉकथ्रूमध्ये कायम ठेवले आहे
  `gpt-4.1-mini`, जे SFT ला समर्थन देते/DPO.
- **तापमान डेमोंमध्ये Llama मॉडेल वापरले.** शिकवणे सुरू ठेवण्यासाठी `temperature` (कोणती रीझनिंग मॉडेल्स
  नाकारणार)हे दाखवणारे, एक `Llama-3.3-70B-Instruct` मॉडेल Foundry Models एंडपॉइंटद्वारे वापरले. नवीन
  `AZURE_INFERENCE_CHAT_MODEL` व्हेरिएबल जोडले `.env.copy`; धडा 04 मधील/06 `githubmodels` नोटबुक्स आणि
  नमुना `06` `js-githubmodels` ते वाचतो (यावर डीफॉल्ट होतो `Llama-3.3-70B-Instruct`) आणि त्यांचे
  `temperature`/`top_p`/`max_tokens` डेमो कायम ठेवतो.
- **JS / GPT-5 साठी .NET नमुने अद्ययावत केले.** काढले `temperature`/`top_p`/`max_tokens` GPT-5
  नमुन्यांमधून (`06` `recipe-app` TypeScript, `06` `.dib` .NET — ज्यामुळे `MaxOutputTokenCount`
  रीझनिंग आउटपुट अपूर्ण कापले जाणार नाही). `06` `js-githubmodels` नमुना आता Llama वापरतो, जेणेकरून त्याचा
  तापमान डेमो कायम राहील. यात `.dib` नोंदवले आहे की `Azure.AI.Inference` + Llama मॉडेल हाच मार्ग आहे
  दाखवण्यासाठी `Temperature` .NET मध्ये.
- जसेच्या तसे ठेवले `gpt-4o-mini` / `gpt-5-mini` जिथे ते अद्याप अचूक आहेत: `tiktoken` टोकन-एन्कोडिंग
  संदर्भ, मॉडेल-कॅटलॉग उपलब्धता याद्या आणि धडा 02 मधील स्पीच मॉडेल्स (`gpt-4o-transcribe`).
- धडा 20 मधील (Mistral) आणि धडा 21 मधील (Meta) नमुने वापरत राहतात `temperature`/`max_tokens` कारण ते लक्ष्य करतात
  Mistral/आणि Llama मॉडेल्स, जे त्या पॅरामीटर्सना समर्थन देतात.

## [2026-07-06] — सामग्रीचे आधुनिकीकरण व अद्ययावतीकरण

2026 साठी अभ्यासक्रम अचूक ठेवण्याकरिता व्यापक अद्ययावतीकरण: आधुनिक API, सध्याची उत्पादन आणि
मॉडेल नावे, अद्ययावत प्रदाता मार्गदर्शन आणि नवीन डेव्हलपर-अनुभव साधने.

### जोडले

- **Microsoft Agent Framework** धड्यातील विभाग `17-ai-agents` एकल चॅट एजंट्सचा समावेश
  टूल्स,/फंक्शन कॉलिंग, Azure OpenAI (Microsoft Foundry) कॉन्फिगरेशन आणि मल्टी-एजंट
  कार्यप्रवाह ऑर्केस्ट्रेशन (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** ऑफलाइन / डिव्हाइसवरील प्रदाता म्हणून दस्तऐवजीकरण केले (Ollama च्या जोडीने) मध्ये
  `00-course-setup/03-providers.md` आणि धडा `19-slm`.
- **सतत एकीकरण कार्यप्रवाह**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (देखभाल केलेल्या `shared/`
    मॉड्यूलवर सक्तीने लागू; अभ्यासक्रमाच्या उर्वरित भागात सूचनात्मक), सूचनात्मक ESLint तपासणी आणि pytest जॉब.
  - `.github/workflows/security.yml` — CodeQL विश्लेषण (Python + JavaScript/TypeScript) आणि
    पुल रिक्वेस्टवरील अवलंबित्व पुनरावलोकन.
- **चाचणी संच** अंतर्गत `tests/` — सामायिक युटिलिटी मॉड्यूलसाठी 41 pytest चाचण्या.
- **Azure OpenAI → Responses API स्थलांतर कौशल्य** अंतर्गत
  `.github/skills/azure-openai-to-responses/` API स्थलांतरास मार्गदर्शन करण्यासाठी वापरले.

### बदल

- **Chat Completions API → Responses API** सर्व Python आणि TypeScript चॅट नमुन्यांमध्ये
  (`client.responses.create(...)` → `response.output_text`), धडे 04, 06, 07, 11 यांसह,
  15 आणि 18, तसेच त्यांच्या README.
- **GitHub Models → Microsoft Foundry Models** गद्य, दुवे आणि नमुन्यांमध्ये सर्वत्र. GitHub Models
  जुलै २०२६ च्या अखेरीस बंद होणार आहे; नमुने आता Microsoft Foundry मॉडेल कॅटलॉगकडे निर्देश करतात आणि वापरतात
  ती `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` पर्यावरण चल.
- **`.env.copy`, `AGENTS.md`, आणि प्रदात्याची कागदपत्रे** Azure OpenAI आता Microsoft Foundry चा भाग असल्याचे दर्शवण्यासाठी अद्ययावत केली, आणि डीफॉल्ट API आवृत्ती वाढवली
  पर्यंत `2024-10-21`.
- **TypeScript नमुने** (धडे 06, 07, 08, 11) कालबाह्य `@azure/openai`
  बीटा SDK वरून `openai` पॅकेजकडे (चॅट अॅप्स Responses API वापरतात; शोध अॅप वापरते
  embeddings क्लायंट).
- **..NET नोटबुक्स** (`dotnet/*.dib`) यावर प्रमाणित केले `Azure.AI.OpenAI` **2.1.0**: धडे 06 आणि 07
  वापरतात `ChatClient` API, धडा 08 वापरतो `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), आणि
  धडा 09 वापरतो `ImageClient` (`GenerateImage`) यासह `gpt-image-1`, जुन्या
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` कडील `1.0.0-beta.9`.
- **उत्पादनांच्या नावांचे आधुनिकीकरण**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (धडे 14, 16, 17) आणि "Bing" → **Microsoft Copilot** (धडा 12), जिथे ते
  सध्याच्या उत्पादनांचा संदर्भ देत होते.
- **DevContainer** (`.devcontainer/`) आता Pylance, Black, Ruff, ESLint, Prettier आणि Copilot विस्तार पुरवतो
  विस्तार सक्षम करतो, सेव्ह करताना फॉरमॅटिंग चालू करतो आणि स्थापित करतो `ruff`, `black`, `mypy`, आणि `pytest` जेणेकरून CI
  तपासण्या स्थानिक पातळीवर पुन्हा करता येतील.
- **प्रतिमा निर्मिती** (धडा 09) शिफारस करतो `gpt-image-1` Azure साठी (Azure कॅटलॉगमधून काढून टाकले
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** पूर्ण झालेले काम प्रतिबिंबित करण्यासाठी अद्ययावत केले (API स्थलांतर, CI,
  DevContainer, चाचण्या) आणि सध्याची तथ्ये (भाषांतरे आपोआप तयार केली जातात
  Azure Co-op Translator द्वारे; Assistants API ची जागा Responses API ने घेतली आहे).

### दुरुस्त्या

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` आता परत करते
  फक्त पांढरी मोकळी जागा असलेल्या इनपुटसाठी रिकामी स्ट्रिंग, “खूप लहान” त्रुटी देण्याऐवजी (याच्याशी सुसंगत
  `None` प्रकरण). नवीन चाचणी संचाद्वारे समस्या शोधून तिच्यासाठी चाचणी समाविष्ट केली.
- **धडा 09 मधील प्रतिमा नमुने** — प्रत्यक्ष त्रुटी दुरुस्त केल्या: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  आणि मॉड्यूलच्या नावावर छाया टाकणारा एक व्हेरिएबल `openai` मॉड्यूल.
- **धडा 15 मधील RAG नोटबुक** — क्लायंट सेटअप दुरुस्त केला, काढून टाकलेले `DataFrame.append`
  याच्या जागी `pd.concat`वापरले, आणि जुन्या SDK चा वापर आधुनिक केला.
- नापसंत केलेली / निवृत्त मॉडेलची नावे (`gpt-3.5-turbo`, `gpt-35-turbo`) यांनी बदलली `gpt-4o-mini`
  सक्रिय नमुन्यांमध्ये; धडा 18 मधील ऐतिहासिक फाइन-ट्यूनिंग आउटपुट जतन करून त्यांना टीप जोडली
  पुन्हा लिहिण्याऐवजी.

### नापसंत केलेल्या / नोंदी

- **Microsoft Foundry Models चे नमुने** जे वापरतात `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` आणि `js-githubmodels` नमुने तसेच धडे 19, 20,
  आणि 21 — Model Inference API वरच राहतात, जी **समर्थन** करत नाही. हे नमुने
  जाणीवपूर्वक त्याच SDK वर ठेवले आहेत.
- `AzureOpenAI()` योग्य असताना जाणीवपूर्वक कायम ठेवले आहे (embeddings आणि प्रतिमा निर्मिती),
  कारण ही कार्यपद्धती Responses API स्थलांतराचा भाग नाही.
- `text-embedding-ada-002` पूर्वगणित embedding निर्देशिका त्यांच्यावर अवलंबून असल्यास त्यांचे संदर्भ कायम ठेवले आहेत.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->