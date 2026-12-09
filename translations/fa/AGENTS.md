# AGENTS.md

## نمای کلی پروژه

این مخزن شامل یک برنامه آموزشی جامع ۲۱ درسی برای آموزش مبانی هوش مصنوعی مولد و توسعه برنامه‌های کاربردی است. این دوره برای مبتدیان طراحی شده و از مفاهیم پایه تا ساخت برنامه‌های آماده استفاده در محیط عملیاتی را پوشش می‌دهد.

**فناوری‌های کلیدی:**
- Python 3.9+ با کتابخانه‌های: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript با Node.js و کتابخانه‌های: `openai` (Azure OpenAI و Microsoft Foundry Models، هر دو از طریق نقطه پایانی `/openai/v1/` در دسترس‌اند)
- نسخه بتای `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK در تاریخ 2026-08-26 از رده خارج شد؛ از آن استفاده نکنید و به‌جای آن از `openai` SDK با نقطه پایانی Foundry `/openai/v1/` استفاده کنید
- Azure OpenAI Service، OpenAI API و Microsoft Foundry Models (GitHub Models در پایان ژوئیه ۲۰۲۶ از رده خارج شد)
- نوت‌بوک‌های Jupyter برای یادگیری تعاملی
- Dev Containers برای محیط توسعه یکپارچه

**ساختار مخزن:**
- ۲۱ پوشه درس شماره‌گذاری‌شده (00-21) شامل فایل‌های README، نمونه‌کدها و تمرین‌ها
- پیاده‌سازی‌های متعدد: نمونه‌های Python، TypeScript و گاهی .NET
- پوشه ترجمه‌ها با نسخه‌هایی به بیش از ۴۰ زبان
- پیکربندی متمرکز از طریق فایل `.env` انجام می‌شود (از `.env.copy` به‌عنوان الگو استفاده کنید)

## دستورهای راه‌اندازی

### راه‌اندازی اولیه مخزن

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### راه‌اندازی محیط Python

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

مخزن شامل یک پیکربندی `.devcontainer` برای GitHub Codespaces یا VS Code Dev Containers است:

1. مخزن را در GitHub Codespaces یا VS Code با افزونه Dev Containers باز کنید
2. Dev Container به‌طور خودکار:
   - وابستگی‌های Python را از این فایل نصب می‌کند: `requirements.txt`
   - اسکریپت پس از ایجاد را اجرا می‌کند (`.devcontainer/post-create.sh`)
   - هسته Jupyter را راه‌اندازی می‌کند

## روند توسعه

### متغیرهای محیطی

همه درس‌هایی که به دسترسی API نیاز دارند از متغیرهای محیطی تعریف‌شده در این فایل استفاده می‌کنند: `.env`:

- `OPENAI_API_KEY` - برای OpenAI API
- `AZURE_OPENAI_API_KEY` - برای Azure OpenAI در Microsoft Foundry (Azure OpenAI Service اکنون بخشی از Microsoft Foundry است: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - نشانی نقطه پایانی Azure OpenAI (نقطه پایانی منبع Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - نام استقرار مدل تکمیل چت (پیش‌فرض دوره: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - نام استقرار مدل تعبیه‌سازی (پیش‌فرض دوره: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - نسخه API (پیش‌فرض: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - برای مدل‌های Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - نشانی پایه منبع Microsoft Foundry (مثلاً `https://<resource-name>.services.ai.azure.com`، بدون پسوند `/models` در انتها) برای فهرست مدل‌های چندارائه‌دهنده؛ نمونه‌ها این مسیر را اضافه می‌کنند: `/openai/v1/` و از `openai` SDK استفاده می‌کنند
- `AZURE_INFERENCE_CREDENTIAL` - کلید API برای Microsoft Foundry Models (جایگزین مورد از رده خارج‌شده `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - یک مدل غیراستدلالی (مثلاً `Llama-3.3-70B-Instruct`) که در نمونه‌های `temperature` استفاده می‌شود، زیرا مدل‌های استدلالی از کنترل‌های نمونه‌گیری پشتیبانی نمی‌کنند

### قراردادهای مدل (مهم)

- **مدل پیش‌فرض چت `gpt-5-mini`** است؛ یک مدل **استدلالی** فعلی که از رده خارج نشده است. از سال ۲۰۲۶ مدل‌های قدیمی‌تر «mini» با قابلیت تنظیم دما (`gpt-4o-mini`, `gpt-4.1-mini`) در حال *خروج از رده هستند*, بنابراین این دوره خانواده GPT-5 را به‌عنوان استاندارد انتخاب کرده است.
- **مدل‌های استدلالی `temperature` و `top_p`**, را نمی‌پذیرند و از `max_output_tokens` (Responses API) / `max_completion_tokens` (تکمیل چت) به‌جای `max_tokens`استفاده می‌کنند. به نمونه‌هایی که **را** فراخوانی می‌کنند، `temperature`/`top_p`/`max_tokens` اضافه نکنید؛ این موارد: `gpt-5-mini`.
- **برای نمایش `temperature`**, نمونه‌ها از یک مدل **Llama** استفاده می‌کنند (`Llama-3.3-70B-Instruct`) از طریق نقطه پایانی Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). مدل‌های استدلالی را به‌جای تنظیمات نمونه‌گیری، با مهندسی پرامپت و کنترل‌های استدلال هدایت کنید.
- **تنظیم دقیق (درس ۱۸)** این مورد را حفظ می‌کند: `gpt-4.1-mini`؛ GPT-5 فقط از تنظیم دقیق تقویتی (RFT)پشتیبانی می‌کند، نه تنظیم دقیق نظارت‌شده (SFT) که در آن درس نشان داده شده است.
- درس‌های ۲۰ (Mistral) و ۲۱ (Meta) این موارد را حفظ می‌کنند: `temperature`/`max_tokens` زیرا برای مدل‌های Mistral/Llama هستند که از آن‌ها پشتیبانی می‌کنند.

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

### اجرای نوت‌بوک‌های Jupyter

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### کار با انواع مختلف درس

- **"درس‌های Learn"**: بر مستندات README.md و مفاهیم تمرکز دارند
- **"درس‌های Build"**: شامل نمونه‌کدهای اجرایی در Python و TypeScript هستند
- هر درس یک README.md با مطالب نظری، شرح گام‌به‌گام کد و پیوند به محتوای ویدیویی دارد

## راهنمای سبک کدنویسی

### Python

- از `python-dotenv` برای مدیریت متغیرهای محیطی استفاده کنید
- کتابخانه `openai` را برای تعامل با API وارد کنید
- از `pylint` برای بررسی سبک کد استفاده کنید (برخی نمونه‌ها برای سادگی شامل `# pylint: disable=all` هستند)
- از قراردادهای نام‌گذاری PEP 8 پیروی کنید
- اطلاعات احراز هویت API را در فایل `.env` ذخیره کنید، هرگز در کد قرار ندهید

### TypeScript

- از بسته `dotenv` برای متغیرهای محیطی استفاده کنید
- پیکربندی TypeScript در `tsconfig.json` برای هر برنامه قرار دارد
- از بسته `openai` برای هر دو سرویس Azure OpenAI و Microsoft Foundry Models استفاده کنید (کلاینت را به نقطه پایانی `/openai/v1/` متصل کنید). برای مدل‌های OpenAI مانند `client.responses.create` این تابع را فراخوانی کنید: `gpt-5-mini`؛ از `client.chat.completions.create` برای مدل‌های غیر OpenAI (مثلاً Llama و Mistral) و برای نمونه‌های نمایشی `temperature` استفاده کنید
- از `nodemon` برای توسعه با بارگذاری مجدد خودکار استفاده کنید
- پیش از اجرا بیلد کنید: `npm run build` سپس `npm start`

### قراردادهای عمومی

- نمونه‌کدها را ساده و آموزشی نگه دارید
- برای توضیح مفاهیم کلیدی توضیحات کد اضافه کنید
- کد هر درس باید مستقل و قابل اجرا باشد
- نام‌گذاری یکسانی به کار ببرید: پیشوند `aoai-` برای Azure OpenAI، `oai-` برای OpenAI API، `githubmodels-` برای Microsoft Foundry Models (پیشوند قدیمی باقی‌مانده از دوره GitHub Models)

## راهنمای مستندسازی

### سبک Markdown

- همه نشانی‌ها باید بدون فاصله اضافی در قالب `[text](../../url)` قرار گیرند
- پیوندهای نسبی باید با `./` یا این مورد شروع شوند: `../`
- همه پیوندهای دامنه‌های Microsoft باید شامل شناسه رهگیری باشند: `?WT.mc_id=academic-105485-koreyst`
- در نشانی‌ها از شناسه‌های زبان و منطقه مختص کشور استفاده نکنید (اجتناب کنید از `/en-us/`)
- تصاویر با نام‌های توصیفی در پوشه `./images` ذخیره می‌شوند
- در نام فایل‌ها از نویسه‌های انگلیسی، اعداد و خط تیره استفاده کنید

### پشتیبانی از ترجمه

- مخزن از طریق GitHub Actions خودکار، از بیش از ۴۰ زبان پشتیبانی می‌کند
- ترجمه‌ها در پوشه `translations/` ذخیره می‌شوند
- ترجمه ناقص ارسال نکنید
- ترجمه‌های ماشینی پذیرفته نمی‌شوند
- تصاویر ترجمه‌شده در پوشه `translated_images/` ذخیره می‌شوند

## آزمایش و اعتبارسنجی

### بررسی‌های پیش از ارسال

این مخزن از GitHub Actions برای اعتبارسنجی استفاده می‌کند. پیش از ارسال PR:

1. **بررسی پیوندهای Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **آزمایش دستی**:
   - نمونه‌های Python را آزمایش کنید: venv را فعال و اسکریپت‌ها را اجرا کنید
   - نمونه‌های TypeScript را آزمایش کنید: `npm install`, `npm run build`, `npm start`
   - بررسی کنید متغیرهای محیطی به‌درستی پیکربندی شده باشند
   - بررسی کنید کلیدهای API با نمونه‌کدها کار کنند

3. **نمونه‌کدها**:
   - اطمینان حاصل کنید همه کدها بدون خطا اجرا می‌شوند
   - در صورت امکان با هر دو سرویس Azure OpenAI و OpenAI API آزمایش کنید
   - در موارد پشتیبانی‌شده، عملکرد نمونه‌ها با Microsoft Foundry Models را بررسی کنید

### نبود آزمایش خودکار

این یک مخزن آموزشی متمرکز بر آموزش‌ها و نمونه‌هاست. هیچ آزمایش واحد یا یکپارچه‌سازی برای اجرا وجود ندارد. اعتبارسنجی عمدتاً شامل موارد زیر است:
- آزمایش دستی نمونه‌کدها
- استفاده از GitHub Actions برای اعتبارسنجی Markdown
- بازبینی محتوای آموزشی توسط جامعه

## راهنمای درخواست ادغام

### پیش از ارسال

1. در صورت امکان تغییرات کد را در هر دو زبان Python و TypeScript آزمایش کنید
2. اعتبارسنجی Markdown را اجرا کنید (در PR به‌طور خودکار آغاز می‌شود)
3. اطمینان حاصل کنید همه نشانی‌های Microsoft دارای شناسه رهگیری هستند
4. معتبر بودن پیوندهای نسبی را بررسی کنید
5. بررسی کنید تصاویر به‌درستی ارجاع داده شده‌اند

### قالب عنوان PR

- از عنوان‌های توصیفی استفاده کنید: `[Lesson 06] Fix Python example typo` یا `Update README for lesson 08`
- در صورت لزوم به شماره issue اشاره کنید: `Fixes #123`

### توضیحات PR

- توضیح دهید چه چیزی و چرا تغییر کرده است
- به issueهای مرتبط پیوند دهید
- برای تغییرات کد مشخص کنید کدام نمونه‌ها آزمایش شده‌اند
- برای PRهای ترجمه، همه فایل‌های لازم برای ترجمه کامل را اضافه کنید

### الزامات مشارکت

- توافق‌نامه Microsoft CLA را امضا کنید (در اولین PR به‌صورت خودکار)
- پیش از ایجاد تغییرات، مخزن را در حساب خود فورک کنید
- برای هر تغییر منطقی یک PR ایجاد کنید (اصلاحات نامرتبط را ترکیب نکنید)
- در صورت امکان PRها را کوچک و متمرکز نگه دارید

## روندهای کاری رایج

### افزودن نمونه‌کد جدید

1. به پوشه درس مربوطه بروید
2. نمونه را در زیرپوشه `python/` یا `typescript/` ایجاد کنید
3. از قرارداد نام‌گذاری پیروی کنید: `{provider}-{example-name}.{py|ts|js}`
4. با اطلاعات احراز هویت واقعی API آزمایش کنید
5. هر متغیر محیطی جدید را در README درس مستند کنید

### به‌روزرسانی مستندات

1. فایل README.md را در پوشه درس ویرایش کنید
2. از دستورالعمل‌های Markdown پیروی کنید (شناسه‌های رهگیری، پیوندهای نسبی)
3. به‌روزرسانی ترجمه‌ها توسط GitHub Actions انجام می‌شود (به‌صورت دستی ویرایش نکنید)
4. معتبر بودن همه پیوندها را بررسی کنید

### کار با Dev Containers

1. مخزن شامل این مورد است: `.devcontainer/devcontainer.json`
2. اسکریپت پس از ایجاد، وابستگی‌های Python را به‌طور خودکار نصب می‌کند
3. افزونه‌های Python و Jupyter از پیش پیکربندی شده‌اند
4. محیط بر اساس این مورد است: `mcr.microsoft.com/devcontainers/universal:2.11.2`

## استقرار و انتشار

این یک مخزن آموزشی است و فرایند استقرار ندارد. از محتوای دوره به روش‌های زیر استفاده می‌شود:

1. **مخزن GitHub**: دسترسی مستقیم به کد و مستندات
2. **GitHub Codespaces**: محیط توسعه فوری با تنظیمات از پیش پیکربندی‌شده
3. **Microsoft Learn**: ممکن است محتوا در پلتفرم رسمی آموزش نیز منتشر شود
4. **docsify**: سایت مستندات ساخته‌شده از Markdown (رجوع کنید به `docsifytopdf.js` و `package.json`)

### ساخت سایت مستندات

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## عیب‌یابی

### مشکلات رایج

**خطاهای وارد کردن ماژول در Python**:
- مطمئن شوید محیط مجازی فعال است
- اجرا کنید: `pip install -r requirements.txt`
- بررسی کنید نسخه Python برابر 3.9+ باشد

**خطاهای بیلد TypeScript**:
- دستور `npm install` را در پوشه برنامه مربوطه اجرا کنید
- سازگاری نسخه Node.js را بررسی کنید
- در صورت نیاز `node_modules` را پاک و مجدداً نصب کنید

**خطاهای احراز هویت API**:
- بررسی کنید فایل `.env` وجود دارد و مقادیر آن درست است
- معتبر بودن و منقضی نشدن کلیدهای API را بررسی کنید
- از درستی نشانی‌های نقاط پایانی برای منطقه خود اطمینان حاصل کنید

**متغیرهای محیطی موجود نیستند**:
- فایل `.env.copy` را کپی کنید به `.env`
- تمام مقادیر موردنیاز درسی را که روی آن کار می‌کنید وارد کنید
- پس از به‌روزرسانی، برنامه خود را مجدداً راه‌اندازی کنید `.env`

## منابع تکمیلی

- [راهنمای راه‌اندازی دوره](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [راهنمای مشارکت](./CONTRIBUTING.md)
- [منشور رفتار](./CODE_OF_CONDUCT.md)
- [سیاست امنیتی](./SECURITY.md)
- [Discord مربوط به Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [مجموعه نمونه‌کدهای پیشرفته](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## نکات خاص پروژه

- این یک **مخزن آموزشی** متمرکز بر یادگیری است، نه کد عملیاتی
- نمونه‌ها عمداً ساده و متمرکز بر آموزش مفاهیم هستند
- کیفیت کد با وضوح آموزشی متعادل شده است
- هر درس مستقل است و می‌توان آن را جداگانه تکمیل کرد
- مخزن از چندین ارائه‌دهنده API پشتیبانی می‌کند: Azure OpenAI، OpenAI، Microsoft Foundry Models و ارائه‌دهندگان آفلاین مانند Foundry Local و Ollama
- محتوا چندزبانه است و از روندهای ترجمه خودکار استفاده می‌کند
- جامعه‌ای فعال در Discord برای پرسش و پشتیبانی وجود دارد

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->