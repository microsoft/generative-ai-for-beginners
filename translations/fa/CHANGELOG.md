# گزارش تغییرات

تمام تغییرات مهم در برنامهٔ درسی هوش مصنوعی مولد برای مبتدیان در این فایل مستند شده‌اند.

قالب بر اساس [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)است. از آنجا که این
برنامهٔ درسی آموزشی است، نه یک بستهٔ نرم‌افزاری نسخه‌بندی‌شده، ورودی‌ها بر اساس تاریخ گروه‌بندی شده‌اند.

## [2026-12-04] — به‌روزرسانی درس ۱۷: توسعهٔ عامل‌ها

### تغییرات

- چارچوب Microsoft Agent Framework به چارچوب اصلی درس ۱۷ تبدیل شد و جایگزین آموزش‌های قدیمی
  executor و پروژهٔ پژوهشی با Foundry Models، چرخه‌های عمر مدیریت‌شدهٔ عامل‌ها،
  مجوزهای ابزار، مشاهده‌پذیری و یک گردش‌کار برای استارتاپ آموزشی شد.
- نمونه‌های تثبیت‌شدهٔ Python 3.11+ و معادل .NET با استفاده از Entra ID، ابزارهای نوع‌دار
  و نشست‌های پایدار اضافه شدند؛ راهنمای راه‌اندازی مشترک و متن جایگزین تصاویر به‌روز شدند.
- ترجمه‌های تولیدشده و فرادادهٔ تصاویر برای بازتولید در گردش‌کار علامت‌گذاری شدند؛
  فایل‌های ترجمه‌شده بدون تغییر ماندند.

## [2026-11-03] — مهاجرت از SDK بازنشسته‌شدهٔ Azure AI Inference

### تغییرات

- نسخهٔ بتای `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK در تاریخ
  [2026-08-26 بازنشسته شد](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  نمونه‌های Microsoft Foundry Models در درس‌های ۰۴، ۰۶، ۰۷، ۰۸، ۱۱ و ۲۱ (`githubmodels-*` و
  `js-githubmodels`) اکنون از نسخهٔ پایدار `openai` SDK در برابر `/openai/v1/` نقطهٔ پایانی Foundry استفاده می‌کنند:
  `client.responses.create()` برای `gpt-5-mini`، و `client.chat.completions.create()` برای
  Llama `temperature` نمونه‌ها و مدل‌های Llama در درس ۲۱. نمونهٔ فراخوانی ابزار در درس ۱۱ با JS اکنون از
  Responses API `function_call` / `function_call_output` استفاده می‌کند.
- `AZURE_INFERENCE_ENDPOINT` اکنون نشانی پایهٔ منبع Foundry است
  (`https://<resource-name>.services.ai.azure.com`، بدون `/models` پسوند)؛ نمونه‌ها اضافه می‌کنند `/openai/v1/`.
- حذف شد `azure-ai-inference` از `requirements.txt`, `pyproject.toml`، و محیط dev container
  و `@azure-rest/ai-inference` / `@azure/core-auth` از ریشه و فایل‌های
  `js-githubmodels` `package.json` بالا برده شد؛ حداقل نسخهٔ Python به `openai` ارتقا یافت `>=1.66.0` (Responses API).

## [2026-07-16] — اعتبارسنجی محتوا + دارایی‌های تصویری درس ۰۹

### تغییرات

- **درس ۱۰ (برنامه‌های هوش مصنوعی کم‌کدنویسی):** دو پیوند منسوخ‌شدهٔ `docs.microsoft.com/powerapps/...` Dataverse
  را با پیوندهای فعلی و `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (تأییدشدهٔ فعال جایگزین کرد).
- **درس ۱۷ (عامل‌های هوش مصنوعی):** یک نمونهٔ قدیمی مدل و نام جای‌نگهدار استقرار را به‌روز کرد (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) در نمونهٔ Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **ریشهٔ مخزن `README.md`:** شناسهٔ رهگیریِ جامانده را به `?WT.mc_id=academic-105485-koreyst` افزود
  *Microsoft for Startups* پیوند.
- **دارایی‌های تصویری درس ۰۹** با مدل `gpt-image` تولید شدند: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`، و
  `images/startup.png` (نمونهٔ قبل در مثال ویرایش/بعد از طریق یک
  `client.images.edit` فراخوانی با ماسک تولیدشده).

### اعتبارسنجی‌شد

- فایل‌های README درس‌های ۰۱، ۰۳، ۰۵، ۱۲، ۱۴ و ۱۶ بررسی شدند — همگی به‌روز هستند (نام‌گذاری و پیوندهای درست Microsoft Foundry
  را دارند)؛ نیازی به تغییر نبود.
- اعتبارسنجی کامل Markdown روی هر ۴۱ فایل Markdown موجود در مخزن انجام شد (به‌جز ترجمه‌ها) از نظر
  مسیرهای مستندات منسوخ، `/en-us/` محلی‌سازی‌های Microsoft، نام‌های قدیمی محصولات و/مدل‌ها، شناسه‌های رهگیریِ مفقود
  و پیوندها و تصاویر نسبی خراب/بررسی شد. فقط شکاف شناسهٔ رهگیریِ *Microsoft for Startups* قابل‌اقدام بود؛ همهٔ هشدارهای دیگر
  مثبت کاذب تأیید شدند (پیوندهای ترجمهٔ خودکار،
  جای‌نگهدارهای توضیح‌داده‌شده و نشانی‌های ساختاریِ شخص ثالث `/en/` بودند).

## [2026-07-15] — درس ۰۹ (برنامه‌های تصویری) بازنویسی برای مدل‌های GPT Image

### تغییرات

- **درس ۰۹، «ساخت برنامه‌های تولید تصویر»"** را بر پایهٔ خانوادهٔ فعلی **`gpt-image`**
  مدل‌ها (پیش‌فرض **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` همچنین به‌طور عمومی در دسترس است)بازنویسی کرد و محتوای قدیمی
  DALL·E 2/3 را جایگزین کرد. اصلاحات مهم:
  - `gpt-image` مدل‌ها تصویر را به‌صورت **base64 (`b64_json`)**, برمی‌گردانند، نه URL. همهٔ نمونه‌ها به‌روزرسانی شدند تا به‌جای دانلود یک
    `base64.b64decode(...)` ، از `url` استفاده کنند `requests`.
  - نسخهٔ API تصویر به `2025-04-01-preview`.
  - بخش ساختگی «temperature» جایگزین شد (مدل‌های تصویر از `temperature`) و بخش مربوط به
    تصویرِ مختص DALL·E-2 **تغییرات** با بخش **ویرایش تصویر** (ماسک/inpainting) جایگزین شد.
  - به‌روزرسانی شد `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`، هر دو
    دفترچهٔ تمرین (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)و دفترچهٔ .NET `.dib` نیز.

### حذف شد

- نمونهٔ منسوخ `python/aoai-app-variation.py` و `python/oai-app-variation.py` حذف شدند
  (`images.create_variation` فقط برای DALL·E-2 است و توسط `gpt-image`).
- ۴ دارایی تصویریِ بدون ارجاع که به بخش مقایسهٔ دمای حذف‌شده مربوط بودند، حذف شدند
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- وابستگی غیرضروری `requests` از نمونه‌های Python درس و فایل requirements حذف شد.

### اعتبارسنجی‌شد

- از ابتدا تا انتها با یک مدل مستقرشده اجرا شد و تأیید شد که جریان رمزگشایی `aoai-app.py` مدل مستقرشدهٔ `gpt-image-1.5` به‌صورت base64
  و ذخیره‌سازی/یک PNG تولید می‌کند. معتبر بودن JSON دفترچه‌ها تأیید شد.

## [2026-07-14] — به‌روزرسانی مدل پیش‌فرض + راهنمای مدل‌های استدلالی

### تغییرات

- **مدل پیش‌فرض چت `gpt-4o-mini` → `gpt-5-mini`** در نمونه‌های قابل‌اجرا در سراسر برنامهٔ درسی،
  مستندات و پیکربندی به‌روزرسانی شد. دلیل این کار وضعیت چرخهٔ عمر مدل‌ها بود: در Microsoft Foundry،
  `gpt-4o-mini` (در 2026-10-01 بازنشسته می‌شود) و کل خانوادهٔ `gpt-4.1` ، (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`در 2026-10-14 بازنشسته می‌شوند) و **در حال منسوخ‌شدن هستند**, ، در حالی که خانوادهٔ **GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) به‌طور عمومی در دسترس است** (در 2027-02-06 بازنشسته می‌شود). موارد به‌روزشده:
  - `.env.copy`, `00-course-setup/03-providers.md` (استقرار پیشنهادی و `az cognitiveservices`
    فرمان‌های استقرار)و فایل‌های README درس‌های ۰۴، ۰۶، ۰۷ و ۱۵.
  - نمونه‌های Python در درس ۰۶ (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) و اسکریپت‌های درس ۰۸.
  - نمونه‌های TypeScript / و JavaScript در درس‌های ۰۶، ۰۷ و ۱۱، و دفترچه‌های `.dib` .NET برای
    درس‌های ۰۶ و ۰۷.
  - دفترچه‌های تمرین در درس‌های ۰۴، ۰۶، ۰۷ و ۱۱ (سلول‌های کد)و `shared/python/api_utils.py`
    نمونه‌های docstring.
- **راهنمای پارامترهای مدل استدلالی (مدل جدید).** `gpt-5-mini` یک مدل *استدلالی* است: از **پشتیبانی**
  نمی‌کند `temperature`/`top_p`و به‌جای آن از `max_completion_tokens` (تکمیل چت) /
  `max_output_tokens` (Responses API) استفاده می‌کند `max_tokens`. بر این اساس:
  - حذف شد `temperature`/`top_p`/`max_tokens` از نمونه‌هایی که اکنون به‌طور پیش‌فرض از `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`استفاده می‌کنند، و از README مربوط به RAG در درس ۱۵).
  - یادداشتی **"مدل‌های استدلالی از `temperature`"** به درس ۰۶ اضافه شد و توضیح می‌دهد که
    مدل‌های استدلالی با **مهندسی پرامپت + کنترل‌های استدلال** هدایت می‌شوند، نه با
    پارامترهای نمونه‌گیری، درحالی‌که `temperature`/`top_p` برای مدل‌های غیر استدلالی همچنان معتبر هستند
    (GPT-4.x، Mistral، Llama، Phi و مدل‌های باز).
- **`gpt-5-mini` برای آموزش تنظیم دقیق استفاده نمی‌شود (درس ۱۸).** GPT-5 فقط از
  تنظیم دقیق تقویتی (RFT)پشتیبانی می‌کند؛ آموزش تنظیم دقیق نظارت‌شدهٔ درس ۱۸ (SFT) از
  `gpt-4.1-mini`پشتیبانی می‌کند؛ این مورد از SFT پشتیبانی می‌کند/و DPO.
- **نمونه‌های دما از یک مدل Llama استفاده می‌کنند.** برای آموزش `temperature` (مدل‌های استدلالی
  چه چیزهایی را رد می‌کنند)، از یک `Llama-3.3-70B-Instruct` مدل از طریق نقطهٔ پایانی Foundry Models استفاده می‌شود. یک متغیر جدید
  `AZURE_INFERENCE_CHAT_MODEL` به `.env.copy`اضافه شد؛ دفترچه‌های درس ۰۴/06 `githubmodels` و
  نمونه `06` `js-githubmodels` آن را می‌خوانند و (به‌عنوان جایگزین از `Llama-3.3-70B-Instruct`) استفاده می‌کنند و
  `temperature`/`top_p`/`max_tokens` نمونه‌هایشان را حفظ می‌کنند.
- **نمونه‌های JS / و .NET برای GPT-5 به‌روزرسانی شدند.** حذف شد `temperature`/`top_p`/`max_tokens` از نمونه‌های GPT-5
  نمونه‌ها (`06` `recipe-app` TypeScript، `06` `.dib` .NET — که همچنین باعث افزایش `MaxOutputTokenCount`
  می‌شود تا خروجی استدلال بریده نشود). نمونهٔ `06` `js-githubmodels` اکنون برای حفظ
  نمایش دما از Llama استفاده می‌کند. بخش `.dib` توضیح می‌دهد که `Azure.AI.Inference` + یک مدل Llama راهی برای
  نمایش `Temperature` در .NET است.
- باقی ماند `gpt-4o-mini` / `gpt-5-mini` در جاهایی که همچنان دقیق هستند: `tiktoken` ارجاعات به کدگذاری توکن،
  فهرست‌های موجودبودن در کاتالوگ مدل‌ها و مدل‌های گفتار درس ۰۲ (`gpt-4o-transcribe`).
- درس ۲۰، مدل (Mistral) و درس ۲۱، مدل (Meta) نمونه‌ها را با `temperature`/`max_tokens` حفظ می‌کنند،
  مدل‌های Mistral/و Llama را هدف می‌گیرند که از آن پارامترها پشتیبانی می‌کنند.

## [2026-07-06] — نوسازی و به‌روزرسانی محتوا

به‌روزرسانی گسترده‌ای برای دقیق نگه‌داشتن برنامهٔ درسی در سال ۲۰۲۶: APIهای جدید، نام‌های فعلی محصولات و
مدل‌ها، راهنمای به‌روزشدهٔ ارائه‌دهندگان و ابزارهای جدید تجربهٔ توسعه‌دهنده.

### افزوده‌شد

- **بخش Microsoft Agent Framework** در درس `17-ai-agents` که عامل‌های گفت‌وگوی تکی،
  ابزارها،/فراخوانی تابع، Azure OpenAI، (Microsoft Foundry،) پیکربندی و هماهنگ‌سازی گردش‌کار
  چندعاملی را پوشش می‌دهد (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** به‌عنوان یک ارائه‌دهندهٔ آفلاین / و روی دستگاه (در کنار Ollama مستند شد) در
  `00-course-setup/03-providers.md` و درس `19-slm`.
- **گردش‌کارهای یکپارچه‌سازی مداوم**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (برای ماژولِ نگه‌داری‌شده اجباری شدند `shared/`
    و در بخش‌های دیگر برنامهٔ درسی جنبهٔ توصیه‌ای دارند)؛ همچنین یک اجرای توصیه‌ای ESLint و یک کار pytest اضافه شد.
  - `.github/workflows/security.yml` — تحلیل CodeQL (Python + JavaScript/TypeScript) و
    بازبینی وابستگی‌ها در درخواست‌های pull.
- **مجموعهٔ آزمون‌ها** زیر `tests/` — ۴۱ آزمون pytest که ماژول ابزار مشترک را پوشش می‌دهند.
- **مهارت مهاجرت Azure OpenAI → Responses API** در
  `.github/skills/azure-openai-to-responses/` برای هدایت مهاجرت API استفاده شد.

### تغییرات

- **Chat Completions API → Responses API** در همهٔ نمونه‌های چت Python و TypeScript
  (`client.responses.create(...)` → `response.output_text`)از جمله درس‌های ۰۴، ۰۶، ۰۷، ۱۱،
  ۱۵ و ۱۸، و همچنین فایل‌های README آن‌ها.
- **GitHub Models → Microsoft Foundry Models** در سراسر متن، پیوندها و نمونه‌ها. GitHub Models
  در پایان ژوئیهٔ ۲۰۲۶ بازنشسته می‌شود؛ نمونه‌ها اکنون به کاتالوگ مدل‌های Microsoft Foundry اشاره می‌کنند و از
  متغیرهای `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` محیط استفاده می‌کنند.
- **`.env.copy`, `AGENTS.md`و مستندات ارائه‌دهنده** به‌روزرسانی شدند تا نشان دهند Azure OpenAI اکنون بخشی از Microsoft Foundry است و نسخهٔ پیش‌فرض API به
  افزایش یافت `2024-10-21`.
- **نمونه‌های TypeScript** (درس‌های 06، 07، 08، 11) از `@azure/openai`
  SDK بتای منسوخ‌شده به بستهٔ `openai` مهاجرت کردند (برنامه‌های گفت‌وگو از Responses API استفاده می‌کنند؛ برنامهٔ جست‌وجو از
  کلاینت embeddings استفاده می‌کند).
- **.دفترچه‌های .NET** (`dotnet/*.dib`) استانداردسازی شدند و از `Azure.AI.OpenAI` **2.1.0**: درس‌های 06 و 07
  از API `ChatClient` استفاده می‌کنند؛ درس 08 از `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)استفاده می‌کند، و
  درس 09 از `ImageClient` (`GenerateImage`) همراه با `gpt-image-1`استفاده می‌کند و جایگزین
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` می‌شود `1.0.0-beta.9`.
- **به‌روزرسانی نام محصولات**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (درس‌های 14، 16، 17) و «Bing» → **Microsoft Copilot** (درس 12)، در مواردی که این نام‌ها به محصولات
  فعلی اشاره داشتند.
- **DevContainer** (`.devcontainer/`) اکنون افزونه‌های Pylance، Black، Ruff، ESLint، Prettier و Copilot را ارائه می‌دهد
  ، قالب‌بندی هنگام ذخیره را فعال می‌کند و `ruff`, `black`, `mypy`را نصب می‌کند، و `pytest` بنابراین بررسی‌های CI
  را می‌توان به‌صورت محلی بازتولید کرد.
- **تولید تصویر** (درس 09) توصیه می‌کند از `gpt-image-1` برای Azure استفاده شود (زیرا کاتالوگ Azure
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** به‌روزرسانی شد تا کارهای تکمیل‌شده را بازتاب دهد (مهاجرت API، CI،
  DevContainer، آزمون‌ها) و اطلاعات فعلی (ترجمه‌ها به‌طور خودکار توسط
  Azure Co-op Translator تولید می‌شوند؛ Assistants API با Responses API جایگزین شده است).

### اصلاح‌شده

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` اکنون برای ورودی‌ای که فقط شامل فاصله‌های خالی است،
  به‌جای ایجاد خطای «خیلی کوتاه»، رشته‌ای خالی برمی‌گرداند (که با
  `None` مورد)سازگار است. این مورد در مجموعهٔ آزمون جدید شناسایی و پوشش داده شده است.
- **نمونه‌های تصویری درس 09** — اشکال‌های واقعی اصلاح شدند: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  و متغیری که `openai` ماژول را تحت‌الشعاع قرار می‌داد.
- **دفترچهٔ RAG درس 15** — راه‌اندازی کلاینت تعمیر شد، `DataFrame.append`
  حذف‌شده با `pd.concat`جایگزین شد و استفاده از SDK قدیمی به‌روز شد.
- منسوخ‌شده / نام‌های مدل بازنشسته‌شده (`gpt-3.5-turbo`, `gpt-35-turbo`) با `gpt-4o-mini`
  موارد استفاده‌شده در نمونه‌های فعال جایگزین شدند؛ خروجی‌های تاریخی تنظیم دقیق در درس 18 حفظ و حاشیه‌نویسی شدند
  و بازنویسی نشدند.

### منسوخ‌شده / یادداشت‌ها

- **نمونه‌های Microsoft Foundry Models** که از `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK استفاده می‌کنند (`client.complete()`) — `githubmodels-*` و `js-githubmodels` نمونه‌ها و درس‌های 19 و 20،
  و 21 — همچنان از Model Inference API استفاده می‌کنند که از **پشتیبانی** Responses API نمی‌کند. این موارد
  عمداً با همان SDK باقی مانده‌اند.
- `AzureOpenAI()` هرجا که همچنان مناسب باشد، عمداً حفظ شده است (برای embeddings و تولید تصویر),
  زیرا این گردش‌کارها بخشی از مهاجرت به Responses API نیستند.
- `text-embedding-ada-002` ارجاع‌ها در مواردی حفظ شده‌اند که یک نمایهٔ embedding ازپیش‌محاسبه‌شده به آن‌ها وابسته است.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->