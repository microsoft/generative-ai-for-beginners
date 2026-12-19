# تبدیلیوں کا ریکارڈ

جنریٹو AI برائے مبتدیان نصاب میں تمام اہم تبدیلیاں اس فائل میں درج ہیں۔

اس فارمیٹ کی بنیاد [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)پر ہے۔ چونکہ یہ ایک
ورژن والے سافٹ ویئر پیکیج کے بجائے سیکھنے کا نصاب ہے، اس لیے اندراجات تاریخ کے لحاظ سے گروپ کیے گئے ہیں۔

## [2026-12-04] — سبق 17 میں ایجنٹ کی تیاری کی تازہ کاری

### تبدیلیاں

- سبق 17 کے لیے Microsoft Agent Framework کو بنیادی فریم ورک بنایا گیا، اور پرانے
  executor اور تحقیقی منصوبے کے ٹیوٹوریلز کی جگہ Foundry Models، منظم ایجنٹ
  لائف سائیکلز، ٹول کی اجازتوں، مشاہدہ پذیری اور تعلیمی اسٹارٹ اپ کے ورک فلو کو شامل کیا گیا۔
- Entra ID، ٹائپڈ ٹولز
  اور محفوظ کردہ سیشنز کے ساتھ Python 3.11+ کے متعین نمونے اور .NET کا مساوی نمونہ شامل کیا؛ مشترکہ سیٹ اپ کی رہنمائی اور تصاویر کا متبادل متن بھی اپ ڈیٹ کیا۔
- تیار کردہ تراجم اور تصاویر کا میٹا ڈیٹا ورک فلو کے ذریعے دوبارہ تیار کرنے کے لیے نشان زد کیا؛
  ترجمہ شدہ فائلوں میں کوئی تبدیلی نہیں کی گئی۔

## [2026-11-03] — ریٹائرڈ Azure AI Inference SDK سے منتقلی

### تبدیلیاں

- بیٹا `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK کو
  [2026-08-26 کو ریٹائر کر دیا گیا](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  سبق 04، 06، 07، 08، 11 اور 21 میں Microsoft Foundry Models کے نمونے (`githubmodels-*` اور
  `js-githubmodels`) اب مستحکم `openai` SDK کو Foundry `/openai/v1/` اینڈ پوائنٹ کے ساتھ استعمال کرتے ہیں:
  `client.responses.create()` کے لیے `gpt-5-mini`، اور `client.chat.completions.create()` کے لیے
  Llama `temperature` ڈیموز اور سبق 21 کے Llama ماڈلز۔ سبق 11 کا JS ٹول کالنگ نمونہ اب
  Responses API `function_call` / `function_call_output` آئٹمز استعمال کرتا ہے۔
- `AZURE_INFERENCE_ENDPOINT` اب Foundry ریسورس کا بنیادی URL ہے
  (`https://<resource-name>.services.ai.azure.com`، کوئی `/models` لاحقہ نہیں)؛ نمونے شامل کرتے ہیں `/openai/v1/`.
- ہٹا دیا `azure-ai-inference` سے `requirements.txt`, `pyproject.toml`، اور ڈیولپمنٹ کنٹینر
  ماحول، اور `@azure-rest/ai-inference` / `@azure/core-auth` روٹ اور
  `js-githubmodels` `package.json` فائلوں سے۔ Python کی کم از کم معاونت کی حد `openai` تک بڑھائی `>=1.66.0` (Responses API).

## [2026-07-16] — مواد کی توثیق + سبق 09 کے تصویری اثاثے

### تبدیلیاں

- **سبق 10 (کم کوڈ والی AI ایپس):** کے دو ریٹائرڈ `docs.microsoft.com/powerapps/...` Dataverse
  لنکس کو موجودہ `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (تصدیق شدہ فعال لنکس سے).
- **سبق 17 (AI ایجنٹس):** میں ایک پرانی ماڈل مثال (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) اور Agent Framework کے نمونے میں ایک عارضی ڈیپلائمنٹ نام کو جدید بنایا
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **روٹ `README.md`:** غائب `?WT.mc_id=academic-105485-koreyst` ٹریکنگ ID کو
  *Microsoft for Startups* لنک میں شامل کیا۔
- **سبق 09 کے تصویری اثاثے** اس ماڈل کے ساتھ دوبارہ تیار کیے گئے: `gpt-image` ماڈل: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`، اور
  `images/startup.png` (ترمیم کی مثال کے پہلے اور/بعد کے جوڑے کو ایک حقیقی
  `client.images.edit` تیار کردہ ماسک کے ساتھ کال کے ذریعے بنایا گیا).

### توثیق

- اسباق 01، 03، 05، 12، 14 اور 16 کی README فائلوں کا جائزہ لیا گیا — سبھی تازہ ترین (Microsoft Foundry کے درست
  ناموں اور لنکس کے مطابق ہیں)؛ کسی تبدیلی کی ضرورت نہیں تھی۔
- ریپوزٹری کی تمام 41 مارک ڈاؤن فائلوں پر مکمل توثیق چلائی گئی (تراجم کے علاوہ) کے لیے
  فرسودہ دستاویزی راستے، `/en-us/` Microsoft کے مقامی ورژن، پرانے پروڈکٹ/ماڈل نام، غائب ٹریکنگ
  IDs، اور ٹوٹے ہوئے نسبتی لنکس/اور تصاویر۔ صرف *Microsoft for Startups* کا ٹریکنگ ID خلا قابلِ اصلاح تھا؛ باقی تمام انتباہات کی غلط مثبت نتائج کے طور پر تصدیق ہوئی
  ؛ باقی تمام انتباہات غلط مثبت ثابت ہوئے (خودکار طور پر تیار کردہ ترجمہ لنکس،
  تبصرے میں بند عارضی جگہیں، اور تیسرے فریق کے `/en/` ساختی URLs).

## [2026-07-15] — سبق 09 (تصویری اطلاقات) GPT Image Models کے لیے ازسرنو تحریر

### تبدیلیاں

- **سبق 09، "تصویر بنانے والی ایپلی کیشنز کی تیاری،" کو موجودہ"** کے مطابق ازسرنو لکھا **`gpt-image`**
  ماڈل فیملی (طے شدہ **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` اب GA بھی ہے)، اور پرانے
  DALL·E 2/اور 3 کے مواد کی جگہ نئے مواد نے لے لی۔ اہم درستگیاں:
  - `gpt-image` ماڈلز تصویر کو **base64 (`b64_json`)**, کی صورت میں واپس کرتے ہیں، URL کے طور پر نہیں۔ تمام نمونوں کو اپ ڈیٹ کیا تاکہ وہ
    `base64.b64decode(...)` ڈاؤن لوڈ کرنے کے بجائے `url` کے ساتھ `requests`.
  - امیج API کا ورژن بڑھا کر `2025-04-01-preview`.
  - من گھڑت "temperature" سیکشن کو ہٹا دیا (امیج ماڈلز temperature نہیں لیتے `temperature`) اور
    صرف DALL·E-2 کے لیے موجود **variations** مواد کی جگہ **تصویر میں ترمیم** (ماسک/inpainting) کا سیکشن شامل کیا۔
  - اپ ڈیٹ کیا `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`، دونوں
    اسائنمنٹ نوٹ بکس (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)، اور .NET `.dib` نوٹ بک بھی۔

### ہٹایا گیا

- پرانا `python/aoai-app-variation.py` اور `python/oai-app-variation.py` نمونے حذف کیے
  (`images.create_variation` صرف DALL·E-2 کے لیے ہے اور اس کی معاونت `gpt-image`).
- درجۂ حرارت کے موازنے والے حذف شدہ سیکشن سے وابستہ 4 غیر استعمال شدہ تصویری اثاثے حذف کیے
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- غیر ضروری `requests` انحصار کو سبق کے Python نمونوں اور requirements سے ہٹایا

### توثیق

- چلایا `aoai-app.py` تعینات کردہ ماڈل کے ساتھ سرے سے آخر تک، اور تصدیق کی کہ base64 `gpt-image-1.5` ڈی کوڈ
  اور/محفوظ کرنے کے عمل سے PNG بنتی ہے۔ نوٹ بکس کے JSON درست ہونے کی تصدیق کی گئی۔

## [2026-07-14] — طے شدہ ماڈل کی تازہ کاری + استدلالی ماڈلز کی رہنمائی

### تبدیلیاں

- **طے شدہ چیٹ ماڈل `gpt-4o-mini` → `gpt-5-mini`** نصاب کے چلنے کے قابل نمونوں،
  دستاویزات اور تشکیل میں۔ اس کی وجہ ماڈل کی لائف سائیکل کی حالت تھی: Microsoft Foundry میں،
  `gpt-4o-mini` (2026-10-01 کو ریٹائر ہو رہا ہے) اور پوری `gpt-4.1` فیملی (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`، 2026-10-14 کو ریٹائر ہو رہی ہے) جبکہ **ریٹائر کیے جا رہے ہیں**, ، اس کے برعکس **GPT-5 فیملی
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) عام دستیابی پر ہے** (2027-02-06 کو ریٹائر ہو رہا ہے)۔ اپ ڈیٹ کردہ:
  - `.env.copy`, `00-course-setup/03-providers.md` (تجویز کردہ ڈیپلائمنٹ اور `az cognitiveservices`
    ڈیپلائے کرنے کے کمانڈز)، اور اسباق 04، 06، 07 اور 15 کی README فائلیں۔
  - سبق 06 کے Python نمونے (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) اور سبق 08 کے اسکرپٹس۔
  - TypeScript / اسباق 06، 07 اور 11 کے JavaScript نمونے، اور `.dib` کے .NET نوٹ بکس برائے
    اسباق 06 اور 07۔
  - اسباق 04، 06، 07 اور 11 کی اسائنمنٹ نوٹ بکس (کوڈ سیلز)، نیز `shared/python/api_utils.py`
    ڈاک اسٹرنگ کی مثالیں۔
- **استدلالی ماڈل کے پیرامیٹرز سے متعلق رہنمائی (نیا).** `gpt-5-mini` ایک *استدلالی* ماڈل ہے: یہ **معاونت نہیں کرتا**
  ، اور استعمال کرتا ہے `temperature`/`top_p`، جبکہ `max_completion_tokens` (چیٹ کمپلیشنز) /
  `max_output_tokens` (Responses API) کے بجائے `max_tokens`۔ اسی مناسبت سے:
  - ہٹایا گیا `temperature`/`top_p`/`max_tokens` ان نمونوں سے جو اب طے شدہ طور پر استعمال کرتے ہیں `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`، سبق 15 کی RAG README).
  - شامل کیا گیا **"استدلالی ماڈلز استعمال نہیں کرتے `temperature`"** سبق 06 میں ایک نوٹ، جس میں وضاحت کی گئی ہے کہ
    استدلالی ماڈلز کو سمت دی جاتی ہے **پرامپٹ انجینئرنگ + استدلالی کنٹرولز** کے بجائے
    سیمپلنگ کے پیرامیٹرز کے ذریعے، جبکہ `temperature`/`top_p` غیر استدلالی ماڈلز میں بدستور درست رہتے ہیں
    (GPT-4.x، Mistral، Llama، Phi، اوپن ماڈلز).
- **`gpt-5-mini` فائن ٹیوننگ ٹیوٹوریل میں استعمال نہیں ہوتا (سبق 18).** GPT-5 صرف معاونت کرتا ہے
  reinforcement fine-tuning (RFT)؛ سبق 18 کا supervised fine-tuning (SFT) واک تھرو برقرار رکھتا ہے
  `gpt-4.1-mini`، جو SFT کی معاونت کرتا ہے/DPO۔
- **Temperature کے ڈیموز میں Llama ماڈل استعمال ہوتا ہے.** تعلیم جاری رکھنے کے لیے `temperature` (کون سے استدلالی ماڈلز
  مسترد کرتے ہیں)، ایک `Llama-3.3-70B-Instruct` ماڈل Foundry Models اینڈ پوائنٹ کے ذریعے استعمال کیا جاتا ہے۔ ایک نیا
  `AZURE_INFERENCE_CHAT_MODEL` متغیر شامل کیا گیا `.env.copy`؛ سبق 04 کی/06 `githubmodels` نوٹ بکس اور
  نے `06` `js-githubmodels` نمونہ پڑھا (بطور متبادل `Llama-3.3-70B-Instruct`) اور اپنے
  `temperature`/`top_p`/`max_tokens` ڈیموز برقرار رکھے۔
- **JS / .NET کے نمونے GPT-5 کے لیے اپ ڈیٹ کیے گئے.** ہٹایا گیا `temperature`/`top_p`/`max_tokens` GPT-5 کے
  نمونوں سے (`06` `recipe-app` TypeScript، `06` `.dib` .NET — جس سے یہ بھی بڑھتا ہے `MaxOutputTokenCount`
  تاکہ استدلالی آؤٹ پٹ کٹ نہ جائے)۔ `06` `js-githubmodels` نمونہ اب Llama استعمال کرتا ہے تاکہ اس کا
  temperature ڈیمو برقرار رہے۔ `.dib` نوٹ میں بتایا گیا ہے کہ `Azure.AI.Inference` + Llama ماڈل .NET میں
  نمائش کا طریقہ ہے `Temperature` ۔
- برقرار رکھا `gpt-4o-mini` / `gpt-5-mini` جہاں وہ اب بھی درست ہیں: `tiktoken` ٹوکن انکوڈنگ کے
  حوالے، ماڈل کیٹلاگ میں دستیابی کی فہرستیں، اور سبق 02 کے تقریری ماڈلز (`gpt-4o-transcribe`).
- سبق 20 کے (Mistral) اور 21 کے (Meta) نمونے `temperature`/`max_tokens` برقرار رکھتے ہیں کیونکہ ان کا ہدف
  Mistral/اور Llama ماڈلز ہیں، جو ان پیرامیٹرز کی معاونت کرتے ہیں۔

## [2026-07-06] — مواد کی جدید کاری کی تازہ کاری

2026 کے لیے نصاب کو درست رکھنے کی ایک وسیع تازہ کاری: جدید APIs، موجودہ پروڈکٹ نام اور
ماڈل نام، فراہم کنندگان کے لیے تازہ رہنمائی اور ڈیولپر کے تجربے کے نئے ٹولز۔

### شامل کیا گیا

- **Microsoft Agent Framework** سیکشن سبق `17-ai-agents` میں، جس میں واحد چیٹ ایجنٹس،
  ٹولز،/فنکشن کالنگ، Azure OpenAI، (Microsoft Foundry) کی تشکیل، اور ملٹی ایجنٹ
  ورک فلو کی آرکیسٹریشن شامل ہیں (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** کو آف لائن / آلے پر موجود فراہم کنندہ کے طور پر (Ollama کے ساتھ ساتھ) میں دستاویزی شکل دی
  `00-course-setup/03-providers.md` اور سبق `19-slm`.
- **مسلسل انٹیگریشن کے ورک فلوز**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (برقرار رکھے گئے `shared/`
    ماڈیول پر لازمی، نصاب کے باقی حصے میں مشاورتی)، مشاورتی ESLint جانچ، اور pytest جاب۔
  - `.github/workflows/security.yml` — CodeQL تجزیہ (Python + JavaScript/TypeScript) اور
    پل ریکویسٹ پر انحصار کا جائزہ۔
- **ٹیسٹ سویٹ** کے تحت `tests/` — مشترکہ یوٹیلٹی ماڈیول کو جانچنے والے 41 pytest ٹیسٹ۔
- **Azure OpenAI → Responses API منتقلی کی مہارت** کے تحت
  `.github/skills/azure-openai-to-responses/` API کی منتقلی میں رہنمائی کے لیے استعمال کی گئی۔

### تبدیلیاں

- **Chat Completions API → Responses API** تمام Python اور TypeScript چیٹ نمونوں میں
  (`client.responses.create(...)` → `response.output_text`)، بشمول اسباق 04، 06، 07، 11،
  15 اور 18، نیز ان کی README فائلیں۔
- **GitHub Models → Microsoft Foundry Models** نثری متن، لنکس اور نمونوں میں۔ GitHub Models
  جولائی 2026 کے آخر میں بند ہو جائے گا؛ اب نمونے Microsoft Foundry ماڈل کیٹلاگ کی طرف اشارہ کرتے ہیں اور استعمال کرتے ہیں
  درج ذیل `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` ماحولیاتی متغیرات۔
- **`.env.copy`, `AGENTS.md`, اور فراہم کنندہ کی دستاویزات** اپ ڈیٹ کی گئی ہیں تاکہ ظاہر ہو کہ Azure OpenAI اب Microsoft Foundry کا حصہ ہے
  اور ڈیفالٹ API ورژن کو بڑھا کر `2024-10-21`.
- **TypeScript کے نمونے** (اسباق 06، 07، 08، 11) متروک `@azure/openai`
  بیٹا SDK سے منتقل کر دیے گئے ہیں اور اب `openai` پیکیج استعمال کرتے ہیں (چیٹ ایپس Responses API استعمال کرتی ہیں؛ سرچ ایپ استعمال کرتی ہے
  ایمبیڈنگز کلائنٹ).
- **..NET نوٹ بکس** (`dotnet/*.dib`) کو معیاری بنایا گیا ہے `Azure.AI.OpenAI` **2.1.0**: اسباق 06 اور 07
  استعمال کرتے ہیں `ChatClient` API، سبق 08 استعمال کرتا ہے `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)، اور
  سبق 09 استعمال کرتا ہے `ImageClient` (`GenerateImage`) کے ساتھ `gpt-image-1`، اور اس طرح پرانے
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` کی جگہ لے رہا ہے `1.0.0-beta.9`.
- **مصنوعات کے ناموں کو جدید بنانا**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (اسباق 14، 16، 17) اور "Bing" → **Microsoft Copilot** (سبق 12)، جہاں ان ناموں سے مراد
  موجودہ مصنوعات تھیں۔
- **DevContainer** (`.devcontainer/`) اب Pylance، Black، Ruff، ESLint، Prettier، اور Copilot فراہم کرتا ہے
  ایکسٹینشنز، محفوظ کرتے وقت فارمیٹنگ فعال کرتا ہے، اور انسٹال کرتا ہے `ruff`, `black`, `mypy`، اور `pytest` تاکہ CI
  چیکس مقامی طور پر دوبارہ چلائے جا سکیں۔
- **تصویر سازی** (سبق 09) تجویز کرتا ہے `gpt-image-1` Azure کے لیے (Azure کیٹلاگ سے ہٹا دیا گیا
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** مکمل شدہ کام کی عکاسی کے لیے اپ ڈیٹ کیا گیا (API کی منتقلی، CI،
  DevContainer، ٹیسٹس) اور موجودہ حقائق (کا ترجمہ خودکار طور پر
  Azure Co-op Translator کے ذریعے کیا جاتا ہے؛ Assistants API کی جگہ Responses API نے لے لی ہے).

### درست کی گئی خامیاں

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` اب واپس کرتا ہے
  صرف خالی جگہوں پر مشتمل ان پٹ کے لیے خالی سٹرنگ، بجائے اس کے کہ "بہت مختصر" کی خرابی دے (کے مطابق
  `None` کیس). نئی ٹیسٹ سویٹ میں اسے دریافت کرکے کور کیا گیا ہے۔
- **سبق 09 کے تصویری نمونے** — حقیقی خامیاں درست کی گئیں: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  اور ایک متغیر جو `openai` ماڈیول کے نام سے متصادم تھا۔
- **سبق 15 کی RAG نوٹ بک** — کلائنٹ کی ترتیب درست کی گئی، ہٹائے گئے `DataFrame.append`
  کو `pd.concat`سے بدلا گیا، اور پرانے SDK کا استعمال جدید بنایا گیا۔
- متروک / ریٹائر کیے گئے ماڈل نام (`gpt-3.5-turbo`, `gpt-35-turbo`) کی جگہ `gpt-4o-mini`
  فعال نمونوں میں استعمال ہونے والے نام رکھے گئے؛ سبق 18 کے تاریخی فائن ٹیوننگ نتائج محفوظ رکھے گئے اور ان پر وضاحت شامل کی گئی
  انہیں دوبارہ لکھنے کے بجائے۔

### متروک / نوٹس

- **Microsoft Foundry Models کے نمونے** جو استعمال کرتے ہیں `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` اور `js-githubmodels` نمونے اور اسباق 19، 20،
  اور 21 — اب بھی Model Inference API استعمال کرتے ہیں، جو **نہیں** Responses API کو سپورٹ کرتا۔ انہیں
  جان بوجھ کر اسی SDK پر رکھا گیا ہے۔
- `AzureOpenAI()` جہاں اب بھی موزوں ہو، اسے جان بوجھ کر برقرار رکھا گیا ہے (ایمبیڈنگز اور تصویر سازی),
  کیونکہ یہ ورک فلو Responses API کی منتقلی کا حصہ نہیں ہیں۔
- `text-embedding-ada-002` حوالہ جات برقرار رکھے گئے ہیں جہاں پہلے سے تیار کردہ ایمبیڈنگ انڈیکس ان پر منحصر ہے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->