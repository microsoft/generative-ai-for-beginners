# تغییرنگار

همه تغییرات مهم در برنامه درسی هوش مصنوعی مولد برای مبتدیان در این فایل ثبت شده‌اند.

قالب بر اساس [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)است. از آنجا که این یک
برنامه درسی آموزشی است، نه یک بسته نرم‌افزاری نسخه‌بندی‌شده، موارد بر اساس تاریخ گروه‌بندی شده‌اند.

## [2026-12-04] — بازنگری توسعه عامل در درس ۱۷

### تغییرات

- Microsoft Agent Framework به چارچوب اصلی درس ۱۷ تبدیل شد و جایگزین آموزش‌های قدیمی
  executor و پروژه پژوهشی با Foundry Models، چرخه‌های عمر عاملِ مدیریت‌شده،
  مجوزهای ابزار، مشاهده‌پذیری و گردش‌کار یک استارتاپ آموزشی شد.
- نمونه‌های Python 3.11+ تثبیت‌شده و معادل .NET با استفاده از Entra ID، ابزارهای نوع‌دار
  و نشست‌های ماندگار اضافه شدند؛ راهنمای راه‌اندازی مشترک و متن جایگزین تصویر نیز به‌روز شد.
- ترجمه‌های تولیدشده و فراداده تصاویر برای تولید مجدد در گردش‌کار علامت‌گذاری شدند؛
  فایل‌های ترجمه‌شده بدون تغییر باقی ماندند.

## [2026-11-03] — مهاجرت از SDK بازنشسته‌شده Azure AI Inference

### تغییرات

- نسخه بتای `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) این SDK در
  [تاریخ ۲۰۲۶-۰۸-۲۶ بازنشسته شد](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  نمونه‌های Foundry Models در درس‌های ۰۴، ۰۶، ۰۷، ۰۸، ۱۱ و ۲۱ (`githubmodels-*` و
  `js-githubmodels`) اکنون از نسخه پایدار `openai` SDK در برابر نقطه پایانی Foundry استفاده می‌کنند: `/openai/v1/` برای
  `client.responses.create()` ، و `gpt-5-mini`برای `client.chat.completions.create()` نمایش‌های
  Llama `temperature` و مدل‌های Llama درس ۲۱. نمونه فراخوانی ابزار JS درس ۱۱ اکنون از
  Responses API `function_call` / `function_call_output` استفاده می‌کند.
- `AZURE_INFERENCE_ENDPOINT` اکنون نشانی پایه منبع Foundry است
  (`https://<resource-name>.services.ai.azure.com`، بدون `/models` پسوند)؛ نمونه‌ها اضافه می‌کنند `/openai/v1/`.
- حذف شد `azure-ai-inference` از `requirements.txt`, `pyproject.toml`، و کانتینر توسعه
  محیط، و `@azure-rest/ai-inference` / `@azure/core-auth` از ریشه و فایل‌های
  `js-githubmodels` `package.json` بالا برده شد `openai` به `>=1.66.0` (Responses API).

## [2026-07-16] — اعتبارسنجی محتوا + دارایی‌های تصویری درس ۰۹

### تغییرات

- **درس ۱۰ (برنامه‌های هوش مصنوعی کم‌کدنویسی):** دو پیوند بازنشسته `docs.microsoft.com/powerapps/...` Dataverse
  را با پیوندهای جاریِ `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (تأییدشده و فعال).
- **درس ۱۷ (عامل‌های هوش مصنوعی):** یک نمونه قدیمی مدل را به‌روز کرد (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) و یک نام استقرار جای‌نگهدار را در نمونه Agent Framework اصلاح کرد
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **ریشه `README.md`:** شناسه رهگیریِ جامانده را به `?WT.mc_id=academic-105485-koreyst` افزود
  *پیوند Microsoft for Startups* را اضافه کرد.
- **دارایی‌های تصویری درس ۰۹** با مدل `gpt-image` تولید شدند: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`، و
  `images/startup.png` (نمونه ویرایشِ قبل/و بعد از طریق یک
  `client.images.edit` فراخوانی با ماسک تولیدشده ایجاد شد).

### اعتبارسنجی‌شده

- فایل‌های README درس‌های ۰۱، ۰۳، ۰۵، ۱۲، ۱۴ و ۱۶ بررسی شدند — همگی به‌روز هستند (نام‌گذاری درست Microsoft Foundry
  و پیوندها)؛ تغییری لازم نبود.
- اعتبارسنجی کامل Markdown روی هر ۴۱ فایل Markdown موجود در مخزن اجرا شد (بدون احتساب ترجمه‌ها) از نظر
  مسیرهای مستندات منسوخ، `/en-us/` محلی‌سازی‌های Microsoft، نام‌های قدیمی محصول/مدل، شناسه‌های رهگیریِ مفقود،
  و پیوندهای نسبیِ خراب/تصاویر. تنها مورد قابل‌اقدام، شکاف شناسه رهگیریِ *Microsoft for Startups* بود؛ همه هشدارهای دیگر مثبت کاذب تأیید شدند
  بودند (پیوندهای ترجمه خودکار،
  جای‌نگهدارهای توضیح‌داده‌شده و نشانی‌های ساختاری `/en/` شخص ثالث).

## [2026-07-15] — درس ۰۹ (کاربردهای تصویری) بازنویسی برای مدل‌های GPT Image

### تغییرات

- **درس ۰۹ «ساخت برنامه‌های تولید تصویر» بازنویسی شد"** بر اساس خانواده مدل کنونی **`gpt-image`**
  مدل (پیش‌فرض **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` که آن هم به‌طور عمومی در دسترس است)، و محتوای
  قدیمی DALL·E 2/و 3 جایگزین شد. اصلاحات کلیدی:
  - `gpt-image` مدل‌ها تصویر را به‌صورت **base64 (`b64_json`)**, برمی‌گردانند، نه URL. همه نمونه‌ها به‌روزرسانی شدند تا
    `base64.b64decode(...)` به‌جای دانلود یک `url` از `requests`.
  - نسخه API تصویر به `2025-04-01-preview`.
  - بخش ساختگی «temperature» با این توضیح جایگزین شد که (مدل‌های تصویر چنین پارامتری نمی‌پذیرند `temperature`) و بخش
    ویژه تصویر DALL·E-2 درباره **تغییرات** با بخشی درباره **ویرایش تصویر** (ماسک/و inpainting) جایگزین شد.
  - به‌روزرسانی شدند `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`، هر دو
    دفترچه تمرین (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)و دفترچه .NET `.dib` نیز.

### حذف‌شده

- نمونه‌های منسوخ `python/aoai-app-variation.py` و `python/oai-app-variation.py` حذف شدند
  (`images.create_variation` فقط برای DALL·E-2 است و پشتیبانی نمی‌شود `gpt-image`).
- ۴ دارایی تصویری یتیم که به بخش حذف‌شده مقایسه temperature مربوط بودند، حذف شدند
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- وابستگی غیرضروری `requests` از نمونه‌های Python و فایل requirements درس حذف شد

### اعتبارسنجی‌شده

- از ابتدا تا انتها `aoai-app.py` در برابر یک مدل مستقرشده اجرا شد و تأیید شد که جریان `gpt-image-1.5` رمزگشایی base64
  و ذخیره/یک PNG تولید می‌کند. تأیید شد که دفترچه‌ها JSON معتبر هستند.

## [2026-07-14] — به‌روزرسانی مدل پیش‌فرض + راهنمای مدل‌های استدلالی

### تغییرات

- **مدل گفت‌وگوی پیش‌فرض `gpt-4o-mini` → `gpt-5-mini`** در نمونه‌های قابل‌اجرا در سراسر برنامه درسی،
  مستندات و پیکربندی به‌روزرسانی شد. دلیل این تغییر وضعیت چرخه عمر مدل بود: در Microsoft Foundry،
  `gpt-4o-mini` (در تاریخ ۲۰۲۶-۱۰-۰۱ بازنشسته می‌شود) و کل خانواده `gpt-4.1` آن (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`در تاریخ ۲۰۲۶-۱۰-۱۴ بازنشسته می‌شوند) در حال **منسوخ‌شدن هستند،**, در حالی که خانواده **GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) به‌طور عمومی در دسترس است** (در تاریخ ۲۰۲۷-۰۲-۰۶ بازنشسته می‌شود). به‌روزرسانی‌ها:
  - `.env.copy`, `00-course-setup/03-providers.md` (استقرار پیشنهادی و `az cognitiveservices`
    دستورهای استقرار)و فایل‌های README درس‌های ۰۴، ۰۶، ۰۷ و ۱۵.
  - نمونه‌های Python در درس ۰۶ (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) و اسکریپت‌های درس ۰۸.
  - TypeScript / نمونه‌های JavaScript در درس‌های ۰۶، ۰۷ و ۱۱، و `.dib` دفترچه‌های .NET برای
    درس‌های ۰۶ و ۰۷.
  - دفترچه‌های تمرین درس‌های ۰۴، ۰۶، ۰۷ و ۱۱ (سلول‌های کد)و نیز `shared/python/api_utils.py`
    نمونه‌های docstring.
- **راهنمای پارامترهای مدل‌های استدلالی (مدل جدید).** `gpt-5-mini` یک مدل *استدلالی* است: از **پشتیبانی**
  نمی‌کند `temperature`/`top_p`و به‌جای آن از `max_completion_tokens` (تکمیل گفت‌وگو) /
  `max_output_tokens` (Responses API) استفاده می‌کند `max_tokens`. بر همین اساس:
  - حذف شد `temperature`/`top_p`/`max_tokens` از نمونه‌هایی که اکنون به‌طور پیش‌فرض از `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`استفاده می‌کنند؛ همچنین از README مربوط به RAG در درس ۱۵).
  - یادداشتی **"مدل‌های استدلالی از `temperature`"** به درس ۰۶ افزوده شد تا توضیح دهد که
    مدل‌های استدلالی با **مهندسی پرامپت + کنترل‌های استدلال** هدایت می‌شوند، نه با
    پارامترهای نمونه‌گیری، در حالی که `temperature`/`top_p` در مدل‌های غیر استدلالی همچنان معتبرند
    (GPT-4.x، Mistral، Llama، Phi و مدل‌های باز).
- **`gpt-5-mini` در آموزش تنظیم دقیق استفاده نمی‌شود (درس ۱۸).** GPT-5 فقط از
  تنظیم دقیق تقویتی (RFT)پشتیبانی می‌کند؛ آموزش تنظیم دقیق نظارت‌شده درس ۱۸ (SFT) همچنان از
  `gpt-4.1-mini`استفاده می‌کند که از SFT پشتیبانی می‌کند/و DPO.
- **نمایش‌های Temperature از یک مدل Llama استفاده می‌کنند.** برای آموزش `temperature` (کدام مدل‌های استدلالی
  رد می‌کنند)، از یک مدل `Llama-3.3-70B-Instruct` از طریق نقطه پایانی Foundry Models استفاده شد. متغیر جدیدی با نام
  `AZURE_INFERENCE_CHAT_MODEL` به `.env.copy`افزوده شد؛ دفترچه‌های درس ۰۴ و/06 `githubmodels` نمونه
  آن را خواندند `06` `js-githubmodels` و (در صورت نبود، از `Llama-3.3-70B-Instruct`) استفاده کردند و نمایش‌های خود را حفظ کردند
  `temperature`/`top_p`/`max_tokens` .
- **نمونه‌های JS / و .NET برای GPT-5 به‌روزرسانی شدند.** حذف شد `temperature`/`top_p`/`max_tokens` از نمونه‌های GPT-5
  در (`06` `recipe-app` TypeScript، `06` `.dib` .NET — که همچنین باعث افزایش `MaxOutputTokenCount`
  می‌شود تا خروجی استدلالی بریده نشود). نمونه `06` `js-githubmodels` اکنون از Llama استفاده می‌کند تا نمایش
  temperature خود را حفظ کند. فایل `.dib` توضیح می‌دهد که `Azure.AI.Inference` + یک مدل Llama راهی برای
  نمایش `Temperature` در .NET است.
- حفظ شدند `gpt-4o-mini` / `gpt-5-mini` در جاهایی که همچنان دقیق هستند: `tiktoken` ارجاع‌های رمزگذاری توکن،
  فهرست‌های دسترس‌پذیری کاتالوگ مدل و مدل‌های گفتار درس ۰۲ (`gpt-4o-transcribe`).
- نمونه‌های درس ۲۰ با (Mistral) و درس ۲۱ با (Meta) از `temperature`/`max_tokens` استفاده می‌کنند، چون هدف آن‌ها
  مدل‌های Mistral/و Llama است که از این پارامترها پشتیبانی می‌کنند.

## [2026-07-06] — نوسازی و به‌روزرسانی محتوا

به‌روزرسانی گسترده‌ای برای دقیق نگه‌داشتن برنامه درسی در سال ۲۰۲۶: APIهای مدرن، نام‌های کنونی محصولات و
مدل‌ها، راهنمای به‌روز ارائه‌دهندگان و ابزارهای تازه برای تجربه توسعه‌دهندگان.

### افزوده‌شده

- **بخش Microsoft Agent Framework** در درس `17-ai-agents` که عامل‌های گفت‌وگوی تکی،
  ابزارها،/فراخوانی تابع، Azure OpenAI، (Microsoft Foundry،) پیکربندی و هماهنگ‌سازی گردش‌کار
  چندعاملی را پوشش می‌دهد (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** به‌عنوان ارائه‌دهنده آفلاین / روی دستگاه مستند شد (در کنار Ollama) در
  `00-course-setup/03-providers.md` و درس `19-slm`.
- **گردش‌کارهای یکپارچه‌سازی مداوم**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (در ماژول نگه‌داری‌شده اجباری شدند `shared/`
    و در بقیه برنامه درسی توصیه‌ای هستند)؛ همچنین یک بررسی توصیه‌ای ESLint و یک کار pytest افزوده شد.
  - `.github/workflows/security.yml` — تحلیل CodeQL (برای Python + JavaScript،/TypeScript) و
    بررسی وابستگی‌ها در درخواست‌های ادغام.
- **مجموعه آزمون** با `tests/` — ۴۱ آزمون pytest برای ماژول ابزار مشترک.
- **مهارت مهاجرت Azure OpenAI → Responses API** در
  `.github/skills/azure-openai-to-responses/` به‌کار گرفته شد تا مهاجرت API را راهبری کند.

### تغییرات

- **Chat Completions API → Responses API** در همه نمونه‌های گفت‌وگوی Python و TypeScript
  (`client.responses.create(...)` → `response.output_text`)از جمله درس‌های ۰۴، ۰۶، ۰۷، ۱۱،
  ۱۵ و ۱۸، به‌علاوه فایل‌های README آن‌ها.
- **GitHub Models → Microsoft Foundry Models** در سراسر متن، پیوندها و نمونه‌ها. GitHub Models
  در پایان ژوئیهٔ ۲۰۲۶ بازنشسته می‌شود؛ نمونه‌ها اکنون به کاتالوگ مدل‌های Microsoft Foundry اشاره می‌کنند و از
  از `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` متغیرهای محیطی.
- **`.env.copy`, `AGENTS.md`، و مستندات ارائه‌دهنده** به‌روزرسانی شدند تا نشان دهند Azure OpenAI اکنون بخشی از Microsoft Foundry است
  از Microsoft Foundry است و نسخهٔ پیش‌فرض API به `2024-10-21`.
- **نمونه‌های TypeScript** (درس‌های 06، 07، 08، 11) مهاجرت کردند و از SDK بتای منسوخ‌شده `@azure/openai`
  به `openai` بستهٔ (برنامه‌های چت از Responses API استفاده می‌کنند؛ برنامهٔ جست‌وجو از
  کلاینت embeddings).
- **..NET** (`dotnet/*.dib`) یکپارچه شدند و از `Azure.AI.OpenAI` **2.1.0**: درس‌های 06 و 07
  از `ChatClient` API استفاده می‌کنند، درس 08 از `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)، و
  درس 09 از `ImageClient` (`GenerateImage`) همراه با `gpt-image-1`، و جایگزین
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` از `1.0.0-beta.9`.
- **نوسازی نام محصولات**: "Azure AI Studio» / «Azure AI Foundry» → **Microsoft Foundry**
  (درس‌های 14، 16، 17) و «Bing» → **Microsoft Copilot** (درس 12)، در مواردی که به
  محصولات فعلی اشاره داشتند.
- **DevContainer** (`.devcontainer/`) اکنون Pylance، Black، Ruff، ESLint، Prettier و افزونه‌های Copilot را ارائه می‌دهد
  افزونه‌ها را فعال می‌کند، قالب‌بندی هنگام ذخیره را روشن می‌کند و نصب می‌کند `ruff`, `black`, `mypy`، و `pytest` تا بررسی‌های CI
  به‌صورت محلی قابل بازتولید باشند.
- **تولید تصویر** (درس 09) پیشنهاد می‌کند `gpt-image-1` برای Azure (کاتالوگ Azure حذف کرده است
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** به‌روزرسانی شدند تا کارهای تکمیل‌شده را منعکس کنند (مهاجرت API، CI،
  DevContainer، آزمون‌ها) و اطلاعات فعلی (ترجمه‌ها به‌طور خودکار توسط
  Azure Co-op Translator تولید می‌شوند؛ Assistants API با Responses API جایگزین شده است).

### ثابت‌شده

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` اکنون یک
  رشتهٔ خالی برای ورودی‌ای که فقط از فاصلهٔ خالی تشکیل شده است برمی‌گرداند، به‌جای آنکه خطای «بیش از حد کوتاه» ایجاد کند (مطابق با
  `None` حالت). این مورد در مجموعهٔ آزمون جدید پیدا و پوشش داده شد.
- **نمونه‌های تصویر درس 09** — اشکالات واقعی اصلاح شدند: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  و متغیری که نام `openai` ماژول را تحت‌الشعاع قرار می‌داد.
- **دفترچهٔ RAG درس 15** — راه‌اندازی کلاینت اصلاح شد، مورد حذف‌شدهٔ `DataFrame.append`
  با `pd.concat`جایگزین شد و استفاده از SDK قدیمی به‌روز شد.
- منسوخ‌شده / نام مدل‌های بازنشسته (`gpt-3.5-turbo`, `gpt-35-turbo`) با `gpt-4o-mini`
  در نمونه‌های فعال جایگزین شدند؛ خروجی‌های تاریخی تنظیم دقیق در درس 18 حفظ و حاشیه‌نویسی شدند
  به‌جای آنکه بازنویسی شوند.

### منسوخ‌شده / یادداشت‌ها

- **نمونه‌های Microsoft Foundry Models** که از `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK استفاده می‌کنند (`client.complete()`) — `githubmodels-*` و `js-githubmodels` نمونه‌ها و درس‌های 19، 20،
  و 21 — همچنان از Model Inference API استفاده می‌کنند که **از** Responses API پشتیبانی نمی‌کند. این موارد
  عمداً همچنان از آن SDK استفاده می‌کنند.
- `AzureOpenAI()` در مواردی که هنوز مناسب است، عمداً حفظ شده است (embeddings و تولید تصویر),
  زیرا این جریان‌های کاری بخشی از مهاجرت به Responses API نیستند.
- `text-embedding-ada-002` ارجاع‌ها در مواردی حفظ شده‌اند که یک نمایهٔ embedding ازپیش‌محاسبه‌شده به آن‌ها وابسته است.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->