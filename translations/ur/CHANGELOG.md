# تبدیلیوں کا ریکارڈ

Generative AI for Beginners نصاب میں ہونے والی تمام اہم تبدیلیاں اس فائل میں درج ہیں۔

فارمیٹ کی بنیاد [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)پر ہے۔ چونکہ یہ
ورژن شدہ سافٹ ویئر پیکیج کے بجائے ایک تعلیمی نصاب ہے، اس لیے اندراجات تاریخ کے لحاظ سے گروپ کیے گئے ہیں۔

## [2026-12-04] — سبق 17 میں ایجنٹ کی تیاری کی تازہ کاری

### تبدیلیاں

- سبق 17 کے لیے Microsoft Agent Framework کو بنیادی فریم ورک بنایا، اور پرانے
  executor اور تحقیقی پروجیکٹ کے ٹیوٹوریلز کی جگہ Foundry Models، منظم ایجنٹ
  لائف سائیکلز، ٹول کی اجازتیں، مشاہدہ پذیری، اور تعلیمی اسٹارٹ اپ کا ورک فلو شامل کیا۔
- Entra ID، ٹائپ شدہ ٹولز
  اور محفوظ کردہ سیشنز کے ساتھ Python 3.11+ کے پن کردہ نمونے اور مساوی .NET نمونہ شامل کیا؛ مشترکہ سیٹ اپ کی رہنمائی اور تصاویر کا متبادل متن اپ ڈیٹ کیا۔
- خودکار طور پر تیار کردہ تراجم اور تصاویر کے میٹا ڈیٹا کو ورک فلو کے ذریعے دوبارہ تیار کرنے کے لیے نشان زد کیا؛
  ترجمہ شدہ فائلوں میں کوئی تبدیلی نہیں کی گئی۔

## [2026-11-03] — متروک Azure AI Inference SDK سے منتقلی

### تبدیلیاں

- بیٹا `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK کو
  [2026-08-26 کو متروک قرار دیا گیا](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  اسباق 04، 06، 07، 08، 11 اور 21 میں Microsoft Foundry Models کے نمونے (`githubmodels-*` اور
  `js-githubmodels`) اب مستحکم `openai` SDK کو Foundry `/openai/v1/` اینڈ پوائنٹ کے ساتھ استعمال کرتے ہیں:
  `client.responses.create()` کے لیے `gpt-5-mini`، اور `client.chat.completions.create()` کے لیے
  Llama `temperature` ڈیموز اور سبق 21 کے Llama ماڈلز۔ سبق 11 کا JS ٹول کالنگ نمونہ اب
  Responses API `function_call` / `function_call_output` آئٹمز استعمال کرتا ہے۔
- `AZURE_INFERENCE_ENDPOINT` اب Foundry ریسورس کا بنیادی URL ہے
  (`https://<resource-name>.services.ai.azure.com`، اس میں کوئی `/models` سفکس نہیں)؛ نمونے اس کے ساتھ `/openai/v1/`.
- ہٹا دیا `azure-ai-inference` گیا `requirements.txt`, `pyproject.toml`، اور ڈیولپمنٹ کنٹینر
  ماحول، اور `@azure-rest/ai-inference` / `@azure/core-auth` روٹ کی اور
  `js-githubmodels` `package.json` فائلوں سے۔ Python کی `openai` کم از کم ورژن کی شرط `>=1.66.0` (Responses API).

## [2026-07-16] — مواد کی توثیق + سبق 09 کے تصویری اثاثے

### تبدیلیاں

- **سبق 10 (کم کوڈ والی AI ایپس):** میں دو متروک `docs.microsoft.com/powerapps/...` Dataverse
  لنکس کو موجودہ `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (تصدیق شدہ فعال لنکس سے اپ ڈیٹ کیا۔).
- **سبق 17 (AI ایجنٹس):** میں ماڈل کی ایک پرانی مثال (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) اور Agent Framework کے نمونے میں پلیس ہولڈر ڈیپلائمنٹ نام کو جدید بنایا
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **روٹ `README.md`:** میں گم شدہ `?WT.mc_id=academic-105485-koreyst` ٹریکنگ ID
  *Microsoft for Startups* لنک میں شامل کی۔
- **سبق 09 کے تصویری اثاثے** اس ماڈل کے ساتھ دوبارہ تیار کیے گئے: `gpt-image` ماڈل: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`، اور
  `images/startup.png` (ایڈیٹنگ کی مثال میں پہلے والی/اور بعد والی تصاویر حقیقی
  `client.images.edit` کال کے ذریعے تیار کردہ ماسک کے ساتھ بنائی گئیں).

### توثیق

- اسباق 01، 03، 05، 12، 14 اور 16 کے README فائلوں کا جائزہ لیا — سب تازہ ہیں (Microsoft کی درست موجودہ نام گذاری اور لنکس کے ساتھ
  موجودہ نام گذاری اور لنکس)؛ کسی تبدیلی کی ضرورت نہیں تھی۔
- ریپوزٹری میں موجود تمام 41 Markdown فائلوں کی مکمل توثیق چلائی (تراجم کو خارج کر کے) ان کے لیے
  متروک دستاویزاتی راستے، `/en-us/` Microsoft لوکیلز، پرانے پروڈکٹ/ماڈل کے نام، گم شدہ ٹریکنگ
  IDs، اور ٹوٹے ہوئے نسبتی لنکس/اور تصاویر کی جانچ کی۔ صرف ایک *Microsoft for Startups* ٹریکنگ ID کی کمی قابلِ کارروائی تھی؛
  باقی تمام نشان دہیوں کو غلط مثبت قرار دیا گیا (خودکار طور پر تیار کردہ ترجمہ لنکس،
  تبصرے میں بند پلیس ہولڈرز، اور تیسرے فریق کے `/en/` ساختی URLs).

## [2026-07-15] — سبق 09 (تصویری ایپلیکیشنز) GPT Image Models کے لیے ازسرِنو تحریر

### تبدیلیاں

- **سبق 09، "تصویر بنانے والی ایپلیکیشنز کی تیاری" کو موجودہ"** کے مطابق دوبارہ لکھا **`gpt-image`**
  ماڈل فیملی (پہلے سے طے شدہ **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` اور اب عام دستیابی میں بھی ہے)، اور اس کی جگہ
  پرانے DALL·E 2/اور 3 کے مواد کو تبدیل کیا۔ اہم تصحیحات:
  - `gpt-image` ماڈلز تصویر کو **base64 (`b64_json`)**, کی صورت میں واپس کرتے ہیں، URL کی صورت میں نہیں۔ تمام نمونوں کو اپ ڈیٹ کیا تاکہ وہ
    `base64.b64decode(...)` ڈاؤن لوڈ کرنے کے بجائے `url` استعمال کریں `requests`.
  - تصویری API کا ورژن اس پر اپ گریڈ کیا `2025-04-01-preview`.
  - من گھڑت "temperature" والے حصے کی جگہ لے لی (تصویری ماڈلز temperature نہیں لیتے `temperature`) اور
    صرف DALL·E 2 والی تصاویر کے **variations** کے مواد کی جگہ **تصویر میں ترمیم** (کے ماسک/اور inpainting) کا سیکشن شامل کیا۔
  - اپ ڈیٹ کیا `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`، دونوں
    اسائنمنٹ نوٹ بکس (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)، اور .NET `.dib` نوٹ بک کو۔

### ہٹایا

- متروک `python/aoai-app-variation.py` اور `python/oai-app-variation.py` نمونے حذف کیے
  (`images.create_variation` صرف DALL·E 2 کے لیے ہے اور اس کی معاونت نہیں کی جاتی `gpt-image`).
- ہٹائے گئے temperature موازنے کے سیکشن سے وابستہ 4 یتیم تصویری اثاثے حذف کیے
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- غیر ضروری `requests` انحصار کو سبق کے Python نمونوں اور requirements سے ہٹایا۔

### توثیق

- چلایا `aoai-app.py` تعینات کیے گئے `gpt-image-1.5` ماڈل کے ذریعے مکمل جانچ کی اور تصدیق کی کہ base64
  ڈی کوڈ/اور محفوظ کرنے کا عمل PNG بناتا ہے۔ نوٹ بکس کی درست JSON ہونے کی تصدیق کی گئی۔

## [2026-07-14] — ڈیفالٹ ماڈل کی تازہ کاری + استدلالی ماڈل کے لیے رہنمائی

### تبدیلیاں

- **ڈیفالٹ چیٹ ماڈل `gpt-4o-mini` → `gpt-5-mini`** نصاب کے قابلِ اجرا نمونوں میں
  دستاویزات اور کنفیگریشن کو اپ ڈیٹ کیا۔ یہ تبدیلی ماڈلز کے لائف سائیکل اسٹیٹس کی وجہ سے کی گئی: Microsoft Foundry پر،
  `gpt-4o-mini` (2026-10-01 کو متروک ہو جاتا ہے) اور پوری `gpt-4.1` فیملی (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`2026-10-14 کو متروک ہو جاتی ہے) جبکہ وہ **متروک ہو رہے ہیں**, اور **GPT-5 فیملی
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) عام دستیابی میں ہے** (2027-02-06 کو متروک ہو جاتی ہے). اپ ڈیٹ کیے گئے:
  - `.env.copy`, `00-course-setup/03-providers.md` (تجویز کردہ ڈیپلائمنٹ اور `az cognitiveservices`
    ڈیپلائمنٹ کمانڈز)، اور اسباق 04، 06، 07 اور 15 کے README فائلز۔
  - سبق 06 کے Python نمونے (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) اور سبق 08 کے اسکرپٹس۔
  - TypeScript / اسباق 06، 07 اور 11 کے JavaScript نمونے، اور `.dib` کے .NET نوٹ بکس
    اسباق 06 اور 07 کے۔
  - اسباق 04، 06، 07 اور 11 کے اسائنمنٹ نوٹ بکس (کوڈ سیلز)، نیز `shared/python/api_utils.py`
    docstring کی مثالیں۔
- **استدلالی ماڈل کے پیرامیٹرز سے متعلق رہنمائی (نیا).** `gpt-5-mini` ایک *استدلالی* ماڈل ہے: یہ **معاونت نہیں کرتا**
  اور استعمال کرتا ہے `temperature`/`top_p`، اور اس کے بجائے `max_completion_tokens` (چیٹ کمپلیشنز) /
  `max_output_tokens` (Responses API) استعمال کرتا ہے `max_tokens`. اسی مناسبت سے:
  - ہٹا دیا `temperature`/`top_p`/`max_tokens` ان نمونوں سے جو اب ڈیفالٹ طور پر یہ استعمال کرتے ہیں `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`، اور سبق 15 کے RAG README سے).
  - شامل کیا **"استدلالی ماڈلز `temperature`"** کا نوٹ سبق 06 میں، جس میں وضاحت کی گئی ہے کہ
    استدلالی ماڈلز کو ان طریقوں سے رہنمائی دی جاتی ہے: **پرامپٹ انجینئرنگ + استدلالی کنٹرولز** کے بجائے
    سیمپلنگ کے کنٹرولز، جبکہ `temperature`/`top_p` غیر استدلالی ماڈلز میں بدستور درست ہیں
    (GPT-4.x، Mistral، Llama، Phi اور اوپن ماڈلز).
- **`gpt-5-mini` فائن ٹیوننگ کے ٹیوٹوریل میں استعمال نہیں ہوتا (سبق 18).** صرف GPT-5 میں
  reinforcement fine-tuning (RFT)کی معاونت ہے؛ سبق 18 میں زیرِ نگرانی فائن ٹیوننگ (SFT) کا طریقۂ کار برقرار ہے
  `gpt-4.1-mini`، جو SFT کی معاونت کرتا ہے/اور DPO کی۔
- **Temperature کے ڈیموز میں Llama ماڈل استعمال کیا.** یہ سکھانے کے لیے `temperature` (کہ استدلالی ماڈلز کن چیزوں کو
  رد کرتے ہیں)، ایک `Llama-3.3-70B-Instruct` ماڈل کو Foundry Models اینڈ پوائنٹ کے ذریعے استعمال کیا گیا۔ ایک نیا
  `AZURE_INFERENCE_CHAT_MODEL` ماحولیاتی متغیر شامل کیا `.env.copy`؛ سبق 04 کی/06 `githubmodels` نوٹ بکس اور
  یہ `06` `js-githubmodels` نمونہ اسے پڑھتا ہے (اگر یہ موجود نہ ہو تو `Llama-3.3-70B-Instruct`) اور اپنے
  `temperature`/`top_p`/`max_tokens` ڈیموز برقرار رکھتے ہیں۔
- **JS / GPT-5 کے لیے اپ ڈیٹ کردہ .NET نمونے.** ہٹایا `temperature`/`top_p`/`max_tokens` GPT-5 کے
  نمونوں سے (`06` `recipe-app` TypeScript، `06` `.dib` .NET — جس سے یہ بھی بڑھتا ہے `MaxOutputTokenCount`
  تاکہ استدلالی آؤٹ پٹ کٹ نہ جائے). `06` `js-githubmodels` نمونہ اب Llama استعمال کرتا ہے تاکہ اس کا
  temperature ڈیمو برقرار رہے۔ `.dib` نوٹ کرتا ہے `Azure.AI.Inference` + Llama ماڈل وہ طریقہ ہے جس سے
  مظاہرہ کیا جا سکتا ہے `Temperature` .NET میں۔
- برقرار رکھا `gpt-4o-mini` / `gpt-5-mini` جہاں وہ اب بھی درست ہیں: `tiktoken` ٹوکن انکوڈنگ
  کے حوالے، ماڈل کیٹلاگ میں دستیابی کی فہرستیں، اور سبق 02 کے اسپیچ ماڈلز (`gpt-4o-transcribe`).
- سبق 20 کے (Mistral) اور سبق 21 کے (Meta) نمونوں میں `temperature`/`max_tokens` برقرار ہے
  Mistral/اور Llama ماڈلز کو ہدف بناتے ہیں، جو ان پیرامیٹرز کی معاونت کرتے ہیں۔

## [2026-07-06] — مواد کو جدید بنانے کی تازہ کاری

2026 کے لیے نصاب کو درست رکھنے کی ایک وسیع تازہ کاری: جدید APIs، پروڈکٹس اور
ماڈلز کے موجودہ نام، فراہم کنندگان سے متعلق تازہ رہنمائی، اور ڈیولپر کے تجربے کو بہتر بنانے والے نئے ٹولز۔

### شامل کیا

- **Microsoft Agent Framework** سیکشن سبق `17-ai-agents` میں، جس میں سنگل چیٹ ایجنٹس،
  ٹولز/فنکشن کالنگ، Azure OpenAI (Microsoft Foundry) کنفیگریشن، اور ملٹی ایجنٹ
  ورک فلو کی آرکیسٹریشن شامل ہیں (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** کو آف لائن / ڈیوائس پر فراہم کنندہ (کے طور پر دستاویزی شکل دی) کے ساتھ
  `00-course-setup/03-providers.md` اور سبق `19-slm`.
- **مسلسل انٹیگریشن کے ورک فلوز**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (برقرار رکھے گئے `shared/`
    ماڈیول پر لازمی، نصاب کے باقی حصوں میں مشاورتی)، مشاورتی ESLint جانچ، اور pytest جاب کے ساتھ
  - `.github/workflows/security.yml` — CodeQL تجزیہ (Python + JavaScript/اور) TypeScript
    کے لیے، نیز pull requests پر انحصار کا جائزہ۔
- **ٹیسٹ سوٹ** کے تحت `tests/` — مشترکہ یوٹیلٹی ماڈیول کے لیے 41 pytest ٹیسٹس۔
- **Azure OpenAI → Responses API منتقلی کی مہارت** کے تحت
  `.github/skills/azure-openai-to-responses/` API کی منتقلی میں رہنمائی کے لیے استعمال کی گئی۔

### تبدیلیاں

- **Chat Completions API → Responses API** تمام Python اور TypeScript چیٹ نمونوں میں
  (`client.responses.create(...)` → `response.output_text`)، بشمول اسباق 04، 06، 07، 11،
  15 اور 18، اور ان کے README فائلز۔
- **GitHub Models → Microsoft Foundry Models** نثر، لنکس اور نمونوں میں ہر جگہ۔ GitHub Models
  جولائی 2026 کے آخر میں ریٹائر ہو جائے گا؛ نمونے اب Microsoft Foundry کے ماڈل کیٹلاگ کی طرف اشارہ کرتے ہیں اور استعمال کرتے ہیں
  ان `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` ماحولیاتی متغیرات۔
- **`.env.copy`, `AGENTS.md`، اور فراہم کنندہ کی دستاویزات** اس بات کی عکاسی کے لیے تازہ کی گئیں کہ Azure OpenAI اب حصہ ہے
  Microsoft Foundry کا، اور ڈیفالٹ API ورژن بڑھا کر `2024-10-21`.
- **TypeScript کے نمونے** (اسباق 06، 07، 08، 11) متروک `@azure/openai`
  بیٹا SDK سے منتقل کیے گئے `openai` پیکیج پر (چیٹ ایپس Responses API استعمال کرتی ہیں؛ سرچ ایپ استعمال کرتی ہے
  ایمبیڈنگز کلائنٹ).
- **.NET نوٹ بکس** (`dotnet/*.dib`) کو معیاری بنایا گیا `Azure.AI.OpenAI` **2.1.0**: اسباق 06 اور 07
  استعمال کرتے ہیں `ChatClient` API، سبق 08 استعمال کرتا ہے `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)، اور
  سبق 09 استعمال کرتا ہے `ImageClient` (`GenerateImage`) کے ساتھ `gpt-image-1`، پرانے
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` کی جگہ `1.0.0-beta.9`.
- **مصنوعات کے ناموں کی جدید کاری**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (اسباق 14، 16، 17) اور "Bing" کی جگہ **Microsoft Copilot** (سبق 12)، جہاں ان سے مراد تھیں
  موجودہ مصنوعات۔
- **DevContainer** (`.devcontainer/`) اب Pylance، Black، Ruff، ESLint، Prettier، اور Copilot
  ایکسٹینشنز فراہم کرتا ہے، محفوظ کرتے وقت فارمیٹنگ فعال کرتا ہے، اور انسٹال کرتا ہے `ruff`, `black`, `mypy`، اور `pytest` تاکہ CI کی
  جانچ مقامی طور پر دوبارہ انجام دی جا سکے۔
- **تصاویر کی تیاری** (سبق 09) تجویز کرتا ہے `gpt-image-1` Azure کے لیے (Azure کے کیٹلاگ سے ہٹا دیا گیا
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** مکمل شدہ کام کی عکاسی کے لیے تازہ کیا گیا (API کی منتقلی، CI،
  DevContainer، ٹیسٹ) اور موجودہ حقائق (خودکار طور پر تیار کیے جاتے ہیں
  Azure Co-op Translator کے ذریعے؛ Assistants API کی جگہ Responses API نے لے لی ہے).

### درست کیا گیا

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` اب واپس کرتا ہے
  صرف خالی جگہوں پر مشتمل ان پٹ کے لیے خالی سٹرنگ، بجائے اس کے کہ "بہت مختصر" کی خرابی دے (مطابقت رکھتا ہے
  `None` کیس سے). نئی ٹیسٹ سوٹ میں مسئلہ دریافت کرکے اس کی جانچ شامل کی گئی۔
- **سبق 09 کے تصویری نمونے** — حقیقی خرابیوں کی اصلاح کی گئی: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  اور ایک متغیر جو `openai` ماڈیول کے نام کو چھپا رہا تھا۔
- **سبق 15 کی RAG نوٹ بک** — کلائنٹ کی ترتیب درست کی، ہٹائے گئے `DataFrame.append`
  کی جگہ `pd.concat`استعمال کیا، اور پرانے SDK کے استعمال کو جدید بنایا۔
- متروک / ریٹائر کیے گئے ماڈل کے نام (`gpt-3.5-turbo`, `gpt-35-turbo`) کی جگہ استعمال کیے گئے `gpt-4o-mini`
  فعال نمونوں میں؛ سبق 18 کے تاریخی فائن ٹیوننگ نتائج محفوظ رکھے گئے اور ان پر وضاحتی نوٹ شامل کیے گئے
  دوبارہ لکھنے کے بجائے۔

### متروک / نوٹس

- **Microsoft Foundry Models کے نمونے** جو `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK استعمال کرتے ہیں (`client.complete()`) — وہ `githubmodels-*` اور `js-githubmodels` نمونے اور اسباق 19، 20،
  اور 21 — Model Inference API پر ہی رہتے ہیں، جو **نہیں** Responses API کو سپورٹ کرتا۔ یہ نمونے
  جان بوجھ کر اسی SDK پر رکھے گئے ہیں۔
- `AzureOpenAI()` جہاں اب بھی موزوں ہو، جان بوجھ کر برقرار رکھا گیا ہے (ایمبیڈنگز اور تصویر سازی),
  کیونکہ یہ ورک فلو Responses API کی منتقلی کا حصہ نہیں ہیں۔
- `text-embedding-ada-002` حوالے وہاں برقرار رکھے گئے ہیں جہاں پہلے سے تیار کردہ ایمبیڈنگ انڈیکس ان پر منحصر ہے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->