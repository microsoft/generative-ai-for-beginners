# AGENTS.md

## نمای کلی پروژه

این مخزن شامل برنامهٔ درسی جامعی با ۲۱ درس است که مبانی هوش مصنوعی مولد و توسعهٔ برنامه‌های کاربردی را آموزش می‌دهد. این دوره برای مبتدیان طراحی شده و همه‌چیز را از مفاهیم پایه تا ساخت برنامه‌های آمادهٔ استفاده در محیط عملیاتی پوشش می‌دهد.

**فناوری‌های کلیدی:**
- Python 3.12+ (Python 3.14.11 توصیه می‌شود) به‌همراه کتابخانه‌های: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript با Node.js و کتابخانه‌های: `openai` (Azure OpenAI و Microsoft Foundry Models، هر دو از طریق نقطهٔ پایانی `/openai/v1/` استفاده می‌کنند)
- نسخهٔ بتای `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK در 2026-08-26 بازنشسته شد؛ از آن استفاده نکنید و به‌جای آن از `openai` SDK در برابر نقطهٔ پایانی Foundry `/openai/v1/` استفاده کنید
- Azure OpenAI Service، OpenAI API و Microsoft Foundry Models (GitHub Models در پایان ژوئیهٔ ۲۰۲۶ بازنشسته شد)
- دفترچه‌های Jupyter برای یادگیری تعاملی
- Dev Containers برای محیط توسعهٔ یکسان

**ساختار مخزن:**
- ۲۱ پوشهٔ درس شماره‌گذاری‌شده (00-21) شامل فایل‌های README، نمونه‌کدها و تمرین‌ها
- پیاده‌سازی‌های متعدد: نمونه‌هایی با Python، TypeScript و گاهی .NET
- پوشهٔ ترجمه‌ها با نسخه‌هایی به بیش از ۴۰ زبان
- پیکربندی متمرکز از طریق فایل `.env` فایل (از `.env.copy` به‌عنوان الگو استفاده کنید)

## دستورهای راه‌اندازی

### راه‌اندازی اولیهٔ مخزن

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### راه‌اندازی محیط Python

برای محیط‌های جدید از Python 3.14.11 استفاده کنید. حداقل نسخهٔ پشتیبانی‌شده Python 3.12 است.
برای درس‌هایی که فایل requirements جداگانه دارند، محیط جداگانه‌ای بسازید.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/راه‌اندازی TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### راه‌اندازی Dev Container (توصیه‌شده)

مخزن شامل یک `.devcontainer` پیکربندی برای GitHub Codespaces یا VS Code Dev Containers است:

1. مخزن را در GitHub Codespaces یا VS Code همراه با افزونهٔ Dev Containers باز کنید
2. Dev Container به‌طور خودکار این کارها را انجام می‌دهد:
   - وابستگی‌های Python را از `requirements.txt`
   - اجرای اسکریپت پس از ایجاد (`.devcontainer/post-create.sh`)
   - راه‌اندازی هستهٔ Jupyter

## روند کار توسعه

### متغیرهای محیطی

همهٔ درس‌هایی که به دسترسی API نیاز دارند، از متغیرهای محیطی تعریف‌شده در `.env`:

- `OPENAI_API_KEY` برای OpenAI API
- `AZURE_OPENAI_API_KEY` برای Azure OpenAI در Microsoft Foundry (Azure OpenAI Service اکنون بخشی از Microsoft Foundry است: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` نشانی URL نقطهٔ پایانی Azure OpenAI (نقطهٔ پایانی منبع Foundry)
- `AZURE_OPENAI_DEPLOYMENT` نام استقرار مدل تکمیل چت (پیش‌فرض دوره: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` نام استقرار مدل تعبیه‌سازی (پیش‌فرض دوره: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` نسخهٔ API (پیش‌فرض: `2024-10-21`)
- `HUGGING_FACE_API_KEY` برای مدل‌های Hugging Face
- `AZURE_INFERENCE_ENDPOINT` نشانی پایهٔ منبع Microsoft Foundry (برای مثال، `https://<resource-name>.services.ai.azure.com`، بدون پسوند `/models` پسوند) برای فهرست مدل‌های چندارائه‌دهنده؛ نمونه‌ها این موارد را اضافه می‌کنند: `/openai/v1/` و از `openai` SDK استفاده می‌کنند
- `AZURE_INFERENCE_CREDENTIAL` کلید API برای Microsoft Foundry Models (جایگزین مورد بازنشستهٔ `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` یک مدل غیر استدلالی (برای مثال، `Llama-3.3-70B-Instruct`) که در نمونه‌های `temperature` استفاده می‌شود، چون مدل‌های استدلالی از کنترل‌های نمونه‌برداری پشتیبانی نمی‌کنند

### قراردادهای مدل (مهم)

- **مدل پیش‌فرض چت `gpt-5-mini`** یک مدل **استدلالی** جدید و منسوخ‌نشده است. از سال ۲۰۲۶، مدل‌های قدیمی‌تر «mini» که از temperature پشتیبانی می‌کنند (`gpt-4o-mini`, `gpt-4.1-mini`) در حال *منسوخ‌شدن هستند*, بنابراین برنامهٔ درسی خانوادهٔ GPT-5 را به‌عنوان استاندارد در نظر می‌گیرد.
- **مدل‌های استدلالی `temperature` و `top_p`**, را رد می‌کنند و از `max_output_tokens` (Responses API) / `max_completion_tokens` (Chat Completions) به‌جای `max_tokens`استفاده می‌کنند. به نمونه‌هایی که **اضافه** نکنید `temperature`/`top_p`/`max_tokens` و از `gpt-5-mini`.
- **برای نمایش `temperature`**, نمونه‌ها از یک مدل **Llama** استفاده می‌کنند (`Llama-3.3-70B-Instruct`) از طریق نقطهٔ پایانی Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). مدل‌های استدلالی را به‌جای تنظیمات نمونه‌برداری، با مهندسی اعلان و کنترل‌های استدلال هدایت کنید.
- **تنظیم دقیق (درس ۱۸)** را حفظ می‌کند `gpt-4.1-mini`: GPT-5 فقط از تنظیم دقیق تقویتی پشتیبانی می‌کند (RFT)و نه از تنظیم دقیق نظارت‌شده (SFT) که در آنجا نشان داده شده است.
- درس‌های ۲۰ (Mistral) و ۲۱ (Meta) را حفظ می‌کنند `temperature`/`max_tokens` چون این درس‌ها مدل‌های Mistral و/Llama را هدف می‌گیرند که از آن‌ها پشتیبانی می‌کنند.

### اجرای نمونه‌های Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### اجرای نمونه‌های TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### اجرای دفترچه‌های Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### کار با انواع مختلف درس

- **"درس‌های «Learn»**: بر مستندات README.md و مفاهیم تمرکز کنید
- **"درس‌های «Build»**: شامل نمونه‌کدهای قابل‌اجرا با Python و TypeScript هستند
- هر درس شامل یک README.md با مبانی نظری، شرح کد و پیوندهایی به محتوای ویدئویی است

## دستورالعمل‌های سبک کدنویسی

### Python

- از `python-dotenv` برای مدیریت متغیرهای محیطی استفاده کنید
- کتابخانهٔ `openai` را برای تعامل با API وارد کنید
- از `pylint` برای بررسی کد استفاده کنید (برخی نمونه‌ها برای سادگی شامل `# pylint: disable=all` هستند)
- از قراردادهای نام‌گذاری PEP 8 پیروی کنید
- اعتبارنامه‌های API را در `.env` ذخیره کنید، نه در کد

### TypeScript

- از `dotenv` بستهٔ مربوط به متغیرهای محیطی استفاده کنید
- پیکربندی TypeScript را در `tsconfig.json` برای هر برنامه قرار دهید
- از بستهٔ `openai` برای Azure OpenAI و Microsoft Foundry Models استفاده کنید (کلاینت را به نقطهٔ پایانی `/openai/v1/` هدایت کنید). برای `client.responses.create` مدل‌های OpenAI مانند `gpt-5-mini`از `client.chat.completions.create` برای مدل‌های غیر OpenAI (مانند Llama و Mistral) و برای `temperature` دموها استفاده کنید
- از `nodemon` برای توسعه با بارگذاری مجدد خودکار استفاده کنید
- پیش از اجرا، بسازید: `npm run build` سپس `npm start`

### قراردادهای عمومی

- نمونه‌کدها را ساده و آموزشی نگه دارید
- برای توضیح مفاهیم کلیدی، دیدگاه‌ها را در کد بگنجانید
- کد هر درس باید مستقل و قابل‌اجرا باشد
- از نام‌گذاری یکسان استفاده کنید: `aoai-` پیشوند برای Azure OpenAI، `oai-` برای OpenAI API، `githubmodels-` برای Microsoft Foundry Models (پیشوند قدیمی که از دوران GitHub Models باقی مانده است)

## دستورالعمل‌های مستندسازی

### سبک Markdown

- از پیوندهای توصیفی Markdown استفاده کنید؛ متن پیوند را داخل کروشه و نشانی اینترنتی را داخل پرانتز بنویسید
- پیوندهای نسبی باید با `./` یا `../`
- همهٔ پیوندها به دامنه‌های Microsoft باید شناسهٔ ردیابی داشته باشند: `?WT.mc_id=academic-105485-koreyst`
- پیوندهای منتهی به پوشهٔ تولیدشدهٔ `translations/` به شناسهٔ ردیابی نیاز ندارند؛ بااین‌حال فایل‌های مقصد آن‌ها باید وجود داشته باشند
- در نشانی‌های اینترنتی از زبان‌های محلی مختص کشورها استفاده نکنید (از `/en-us/`)
- تصاویر در پوشهٔ `./images` با نام‌های توصیفی ذخیره شوند
- در نام فایل‌ها از نویسه‌های انگلیسی، عدد و خط تیره استفاده کنید

### پشتیبانی از ترجمه

- مخزن از بیش از ۴۰ زبان با استفاده از GitHub Actions خودکار پشتیبانی می‌کند
- ترجمه‌ها در پوشهٔ `translations/` ذخیره می‌شوند
- ترجمه‌های ناقص ارسال نکنید
- ترجمه‌های ماشینی پذیرفته نمی‌شوند
- تصاویر ترجمه‌شده در پوشهٔ `translated_images/` ذخیره می‌شوند

## آزمایش و اعتبارسنجی

### بررسی‌های پیش از ارسال

این مخزن برای اعتبارسنجی از GitHub Actions استفاده می‌کند. پیش از ارسال درخواست‌های ادغام:

1. **پیوندهای Markdown را بررسی کنید**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **آزمایش دستی**:
   - نمونه‌های Python را آزمایش کنید: محیط venv را فعال کنید و اسکریپت‌ها را اجرا کنید
   - نمونه‌های TypeScript را آزمایش کنید: `npm install`, `npm run build`, `npm start`
   - مطمئن شوید متغیرهای محیطی به‌درستی پیکربندی شده‌اند
   - بررسی کنید که کلیدهای API با نمونه‌کدها کار می‌کنند

3. **نمونه‌کدها**:
   - مطمئن شوید همهٔ کدها بدون خطا اجرا می‌شوند
   - در صورت کاربرد، با Azure OpenAI و OpenAI API آزمایش کنید
   - در صورت پشتیبانی، مطمئن شوید نمونه‌ها با Microsoft Foundry Models کار می‌کنند

### آزمایش‌های خودکار

آزمایش‌های ابزارهای مشترک و بررسی‌های رگرسیون نمونه‌های علمی را از ریشهٔ مخزن اجرا کنید:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

بررسی‌های علمی، کد دفترچه‌ها را با کتابخانه‌های عددی واقعی و پاسخ‌های مصنوعی
ارائه‌دهنده اجرا می‌کنند. این بررسی‌ها دسترس‌پذیری زندهٔ مدل، اعتبارنامه‌ها یا
رفتار سرویس را اعتبارسنجی نمی‌کنند. بررسی‌های ارائه‌دهندهٔ زنده را جدا نگه دارید و هرگز اسرار آن‌ها را ثبت نکنید.

## دستورالعمل‌های درخواست ادغام

### پیش از ارسال

1. در صورت کاربرد، تغییرات کد را هم در Python و هم در TypeScript آزمایش کنید
2. اعتبارسنجی Markdown را اجرا کنید (به‌طور خودکار هنگام ایجاد درخواست ادغام اجرا می‌شود)
3. مطمئن شوید همهٔ نشانی‌های اینترنتی Microsoft شناسهٔ ردیابی دارند
4. بررسی کنید پیوندهای نسبی معتبر باشند
5. مطمئن شوید تصاویر به‌درستی ارجاع داده شده‌اند

### قالب عنوان درخواست ادغام

- از عنوان‌های توصیفی استفاده کنید: `[Lesson 06] Fix Python example typo` یا `Update README for lesson 08`
- در صورت کاربرد، شمارهٔ مسئله را ارجاع دهید: `Fixes #123`

### توضیحات درخواست ادغام

- توضیح دهید چه چیزی و چرا تغییر کرده است
- به مسئله‌های مرتبط پیوند دهید
- برای تغییرات کد، مشخص کنید کدام نمونه‌ها آزمایش شده‌اند
- برای درخواست‌های ادغام ترجمه، همهٔ فایل‌های لازم برای ترجمهٔ کامل را بگنجانید

### شرایط مشارکت

- توافق‌نامهٔ Microsoft CLA را امضا کنید (در نخستین درخواست ادغام به‌طور خودکار انجام می‌شود)
- پیش از ایجاد تغییرات، مخزن را در حساب خود فورک کنید
- برای هر تغییر منطقی یک درخواست ادغام (اصلاحات نامرتبط را با هم ترکیب نکنید)
- در صورت امکان، درخواست‌های ادغام را محدود و کوچک نگه دارید

## روندهای کاری رایج

### افزودن نمونه‌کد جدید

1. به پوشهٔ درس مناسب بروید
2. نمونه را در `python/` یا `typescript/` زیرپوشه ایجاد کنید
3. از قرارداد نام‌گذاری پیروی کنید: `{provider}-{example-name}.{py|ts|js}`
4. با اعتبارنامه‌های واقعی API آزمایش کنید
5. هر متغیر محیطی جدید را در README درس مستند کنید

### به‌روزرسانی مستندات

1. README.md را در پوشهٔ درس ویرایش کنید
2. از دستورالعمل‌های Markdown پیروی کنید (شناسه‌های ردیابی و پیوندهای نسبی)
3. به‌روزرسانی ترجمه‌ها به‌وسیلهٔ GitHub Actions انجام می‌شود (آن‌ها را دستی ویرایش نکنید)
4. معتبر بودن همهٔ پیوندها را آزمایش کنید

### کار با Dev Containers

1. مخزن شامل `.devcontainer/devcontainer.json`
2. اسکریپت پس از ایجاد، وابستگی‌های Python را به‌طور خودکار نصب می‌کند
3. افزونه‌های Python و Jupyter از پیش پیکربندی شده‌اند
4. محیط بر پایهٔ `mcr.microsoft.com/devcontainers/universal:2.13`است و قابلیت Python، نسخهٔ Python 3.14.11 را انتخاب می‌کند

## استقرار و انتشار

این یک مخزن آموزشی است و فرایند استقراری ندارد. برنامهٔ درسی از این راه‌ها در دسترس است:

1. **مخزن GitHub**: دسترسی مستقیم به کد و مستندات
2. **GitHub Codespaces**: محیط توسعهٔ فوری با راه‌اندازی ازپیش‌پیکربندی‌شده
3. **Microsoft Learn**: ممکن است محتوا در پلتفرم رسمی آموزش بازنشر شود
4. **docsify**: وب‌سایت مستنداتی که از Markdown ساخته شده است (نگاه کنید به `docsifytopdf.js` و `package.json`)

### ساخت وب‌سایت مستندات

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## عیب‌یابی

### مشکلات رایج

**خطاهای واردکردن در Python**:
- مطمئن شوید محیط مجازی فعال است
- اجرا کنید `pip install -r requirements.txt`
- بررسی کنید نسخهٔ Python، 3.12 یا جدیدتر باشد (نسخهٔ 3.14.11 توصیه می‌شود)

**خطاهای ساخت TypeScript**:
- اجرا کنید `npm install` در پوشهٔ برنامهٔ مربوطه
- بررسی کنید نسخهٔ Node.js سازگار باشد
- پاک کنید `node_modules` و در صورت نیاز دوباره نصب کنید

**خطاهای احراز هویت API**:
- بررسی کنید `.env` فایل وجود دارد و مقادیر درستی دارد
- بررسی کنید کلیدهای API معتبر و منقضی‌نشده باشند
- مطمئن شوید نشانی‌های اینترنتی نقطهٔ پایانی برای منطقهٔ شما درست هستند

**متغیرهای محیطی یافت نمی‌شوند**:
- کپی کنید `.env.copy` به `.env`
- همهٔ مقادیر لازم برای درسی را که روی آن کار می‌کنید وارد کنید
- پس از به‌روزرسانی، برنامه را دوباره راه‌اندازی کنید `.env`

## منابع بیشتر

- [راهنمای راه‌اندازی دوره](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [دستورالعمل‌های مشارکت](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [آیین‌نامهٔ رفتاری](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [سیاست امنیتی](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord هوش مصنوعی Azure](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [مجموعه‌ای از نمونه‌کدهای پیشرفته](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## یادداشت‌های ویژهٔ پروژه

- این یک مخزن **آموزشی** با تمرکز بر یادگیری است، نه کد تولیدی
- نمونه‌ها عمداً ساده و متمرکز بر آموزش مفاهیم هستند
- کیفیت کد با وضوح آموزشی متعادل شده است
- هر درس مستقل است و می‌توان آن را جداگانه به پایان رساند
- این مخزن از چند ارائه‌دهندهٔ API پشتیبانی می‌کند: Azure OpenAI، OpenAI، Microsoft Foundry Models و ارائه‌دهندگان آفلاین مانند Foundry Local و Ollama
- محتوا چندزبانه است و از گردش‌کارهای ترجمه خودکار استفاده می‌کند
- جامعه‌ای فعال در دیسکورد برای پرسش‌ها و پشتیبانی

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->