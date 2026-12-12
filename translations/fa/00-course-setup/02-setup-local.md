# راه‌اندازی محلی 🖥️

**اگر ترجیح می‌دهید همه‌چیز را روی لپ‌تاپ خود اجرا کنید، از این راهنما استفاده کنید.**   
دو مسیر پیش رو دارید: **(الف) پایتون بومی + محیط مجازی** یا **(ب) کانتینر توسعهٔ VS Code با Docker**.  
هرکدام را که برایتان آسان‌تر است انتخاب کنید؛ هر دو به درس‌های یکسانی می‌رسند.

## ۱. پیش‌نیازها

| ابزار               | نسخه / یادداشت‌ها                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) توصیه‌شده؛ حداقل Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) برای نمونه‌های TypeScript در درس‌های ۶ تا ۹ و ۱۱ |
| **Git**            | آخرین نسخه (همراه Xcode ارائه می‌شود / Git for Windows / مدیر بستهٔ Linux)                   |
| **VS Code**        | اختیاری، اما توصیه‌شده <https://code.visualstudio.com>                             |
| **Docker Desktop** | *فقط* برای گزینهٔ ب. نصب رایگان: <https://docs.docker.com/desktop/>                |

> 💡 **نکته** – ابزارها را در یک ترمینال بررسی کنید:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

برای نمونه‌های TypeScript، پیش از نصب وابستگی‌ها، `node --version` را بررسی کنید. در هر پوشهٔ نمونه، اجرا کنید `npm ci`, `npm run build`، و `npm start`را اجرا کنید. کامپایلر TypeScript 5 موجود را نگه دارید: نمونه‌ها از `ts-node`استفاده می‌کنند که به API کامپایلری نیاز دارد که TypeScript 7 ارائه نمی‌دهد.

پروژهٔ Python برای Python 3.14 اصلاحات اشکال و امنیتی منتشر می‌کند. نسخه‌های Python
3.12 و 3.13 همچنان از اصلاحات امنیتی پشتیبانی می‌شوند، اما برای محیط جدید
نقطهٔ شروع توصیه‌شده نیستند. هنگام انتخاب مفسر، وضعیت نسخه‌های [Python](https://devguide.python.org/versions/)
را بررسی کنید.

به‌جای این‌که فرض کنید نسخهٔ جدیدتری از Python
برای هر درس بسته دارد، با نسخهٔ توصیه‌شده شروع کنید. به‌ویژه، کتابخانهٔ FAISS مورد استفاده در درس ۲۰
به نسخه‌ای نیاز دارد که برای نسخهٔ Python و سیستم‌عامل شما ساخته شده باشد.

## ۲. گزینهٔ الف – پایتون بومی (سریع‌ترین)

### گام ۱: این مخزن را کلون کنید

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### گام ۲: یک محیط مجازی بسازید و فعال کنید

ابتدا اجرا کنید `python --version` تا بررسی کنید ترمینالتان از کدام مفسر استفاده می‌کند.
اگر محیط موجودی را ارتقا می‌دهید، با نصب Python جدیدتر محیط تازه‌ای بسازید
و محیط قدیمی را کپی نکنید. محیط مجازی
بسته‌های این دوره را از پروژه‌های دیگر جدا نگه می‌دارد.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ اکنون باید ابتدای اعلان با (.venv)شروع شود؛ یعنی داخل محیط هستید.

### گام ۳: وابستگی‌ها را نصب کنید

```bash
python -m pip install -r requirements.txt
python -m pip check
```

اگر درسی فایل `requirements.txt`مخصوص خودش را دارد، برای آن درس محیط مجازی جداگانه‌ای بسازید
و به‌جای آن، همان فایل را نصب کنید. این کار نسخه‌های SDK آن را کنار هم نگه می‌دارد؛
برای نمونه، درس ۱۷ از پشتهٔ Agent Framework با نسخه‌های قفل‌شدهٔ جداگانه استفاده می‌کند.

به بخش ۳ دربارهٔ [کلیدهای API](#3-add-your-api-keys)

## ۲. گزینهٔ ب – کانتینر توسعهٔ VS Code (Docker)

ما این مخزن و دوره را با یک [کانتینر توسعه](https://containers.dev?WT.mc_id=academic-105485-koreyst) راه‌اندازی کرده‌ایم که ابزارهای .NET،‏ Node.js و Java در تصویر Universal را حفظ می‌کند و Python 3.14.11 را انتخاب می‌کند. پیکربندی در `.devcontainer/devcontainer.json`قرار دارد. هنگام باز کردن یک نوت‌بوک، **Python (دورهٔ GenAI)** را به‌عنوان کرنل انتخاب کنید.

>**چرا این گزینه را انتخاب کنیم?**
>محیطی یکسان با Codespaces؛ بدون تفاوت ناخواسته در وابستگی‌ها.

### گام ۰: موارد اضافی را نصب کنید

مطمئن شوید که Docker Desktop ```docker --version``` کار می‌کند.
افزونهٔ VS Code Remote – Containers (شناسه: ms-vscode-remote.remote-containers).

### گام ۱: مخزن را در VS Code باز کنید

File ▸ Open Folder… → generative-ai-for-beginners

VS Code افزونهٔ .devcontainer را شناسایی می‌کند/ و اعلانی نمایش می‌دهد.

### گام ۲: دوباره در کانتینر باز کنید

روی «Reopen in Container» کلیک کنید. ساخت اولیه ممکن است چند دقیقه طول بکشد تا Python و بسته‌های دوره نصب شوند.
وقتی اعلان ترمینال ظاهر شد، داخل کانتینر هستید.

## ۲. گزینهٔ ج – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) یک نصب‌کنندهٔ سبک برای نصب [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)، Python و چند بسته است.
خود Conda یک مدیر بسته است که راه‌اندازی و جابه‌جایی میان محیط‌های مجازی مختلف Python [**و بسته‌ها را آسان می‌کند. همچنین برای نصب بسته‌هایی که از طریق**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) در دسترس نیستند، کاربردی است. `pip`.

### گام ۰: Miniconda را نصب کنید

راهنمای نصب [MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) را دنبال کنید تا آن را راه‌اندازی کنید.

```bash
conda --version
```

### گام ۱: یک محیط مجازی بسازید

از فایل `.devcontainer/environment.yml` ارائه‌شده در ریشهٔ مخزن استفاده کنید.

### گام ۲: فایل محیط خود را تکمیل کنید

این فایل آخرین وصلهٔ Python 3.14 موجود در کانال `defaults`
را انتخاب می‌کند. بسته‌های Conda ممکن است دیرتر از نسخه‌های Python.org منتشر شوند؛ اگر همین حالا به مفسر دقیق Python 3.14.11
نیاز دارید، از گزینهٔ الف استفاده کنید.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### گام ۳: محیط Conda خود را بسازید

دستورهای زیر را در ترمینال/خط فرمان

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

اگر با مشکلی روبه‌رو شدید، به راهنمای [محیط‌های Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) مراجعه کنید.

## ۲. گزینهٔ د – Jupyter کلاسیک / Jupyter Lab (در مرورگر شما)

> **این گزینه برای چه کسانی است؟?**  
> برای هرکسی که رابط کلاسیک Jupyter را دوست دارد یا می‌خواهد نوت‌بوک‌ها را بدون VS Code اجرا کند.  

### گام ۱: مطمئن شوید Jupyter نصب است

برای اجرای محلی Jupyter، به ترمینال/خط فرمان بروید، به پوشهٔ دوره وارد شوید و این دستور را اجرا کنید:

```bash
jupyter notebook
```

یا

```bash
jupyterhub
```

با این کار یک نمونهٔ Jupyter راه‌اندازی می‌شود و نشانی اینترنتی دسترسی به آن در پنجرهٔ خط فرمان نمایش داده خواهد شد.

پس از باز کردن نشانی اینترنتی، باید طرح کلی دوره را ببینید و بتوانید به هر `*.ipynb` فایلی بروید. برای نمونه، `08-building-search-applications/python/oai-solution.ipynb`.

## ۳. کلیدهای API خود را اضافه کنید

هنگام ساخت هر نوع برنامه‌ای، ایمن و محافظت‌شده نگه‌داشتن کلیدهای API اهمیت دارد. توصیه می‌کنیم هیچ کلید API را مستقیماً در کد خود ذخیره نکنید. ثبت این اطلاعات در یک مخزن عمومی می‌تواند به مشکلات امنیتی و حتی هزینه‌های ناخواسته منجر شود، اگر عامل مخربی از آن‌ها استفاده کند.
در ادامه، راهنمای گام‌به‌گامی برای ساخت یک فایل `.env` برای Python و افزودن اعتبارنامه‌های Microsoft Foundry Models آمده است:

> **یادداشت:** این راهنما از [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [استفاده می‌کند. درس ۱۷](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) از همان حداقل نسخهٔ Python و احراز هویت Microsoft Entra ID به‌جای کلیدهای API مدل استفاده می‌کند؛ دستورالعمل راه‌اندازی ویژهٔ همان درس را دنبال کنید. ترجیح می‌دهید کاملاً آفلاین کار کنید؟ به [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **به پوشهٔ پروژهٔ خود بروید**: ترمینال یا خط فرمان را باز کنید و به پوشهٔ ریشهٔ پروژه‌ای بروید که می‌خواهید فایل `.env` را در آن بسازید.

   ```bash
   cd path/to/your/project
   ```

2. **فایل `.env` را بسازید**: با ویرایشگر متن دلخواه خود، فایل جدیدی با نام `.env`بسازید. اگر از خط فرمان استفاده می‌کنید، می‌توانید از `touch` (در سیستم‌های مبتنی بر Unix) یا `echo` (در Windows):

   سیستم‌های مبتنی بر Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **فایل `.env` را ویرایش کنید**: فایل `.env` را در ویرایشگر متن باز کنید (برای مثال، VS Code، Notepad++ یا هر ویرایشگر دیگری). این خط‌ها را به فایل اضافه کنید و جای‌نگهدارها را با نشانی پایانی پروژه و کلید API واقعی Microsoft Foundry خود جایگزین کنید:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **فایل را ذخیره کنید**: تغییرات را ذخیره کنید و ویرایشگر متن را ببندید.

5. **نصب `python-dotenv`**: اگر قبلاً این کار را نکرده‌اید، باید بستهٔ `python-dotenv` را نصب کنید تا متغیرهای محیطی از فایل `.env` در برنامهٔ Python شما بارگذاری شوند. می‌توانید آن را با این دستور نصب کنید `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **بارگذاری متغیرهای محیطی در اسکریپت Python**: در اسکریپت Python خود، از بستهٔ `python-dotenv` برای بارگذاری متغیرهای محیطی از فایل `.env` استفاده کنید:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

همین بود! شما با موفقیت یک فایل `.env` ساختید، اعتبارنامه‌های Microsoft Foundry Models را به آن افزودید و آن‌ها را در برنامهٔ Python خود بارگذاری کردید.

🔐 هرگز .env را ثبت نکنید؛ این فایل از قبل در .gitignore قرار دارد.
دستورالعمل‌های کامل ارائه‌دهندگان در [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## ۴. گام بعدی چیست؟

| می‌خواهم…          | رفتن به…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| شروع درس ۱      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| راه‌اندازی یک ارائه‌دهندهٔ LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| با دیگر یادگیرندگان آشنا شوم | [به Discord ما بپیوندید](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## ۵. عیب‌یابی

| نشانه                                   | راه‌حل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python را به PATH اضافه کنید یا پس از نصب ترمینال را دوباره باز کنید            |
| `pip` نمی‌توان چرخ‌ها را ساخت (Windows)       | `pip install --upgrade pip setuptools wheel` سپس دوباره تلاش کنید.        |
| `ModuleNotFoundError: dotenv`             | اجرا کنید `pip install -r requirements.txt` (محیط نصب نشده است).   |
| ساخت Docker ناموفق است *فضای خالی باقی نمانده*        | Docker Desktop ▸ *تنظیمات* ▸ *منابع* → اندازهٔ دیسک را افزایش دهید. |
| VS Code پیوسته درخواست بازگشایی می‌کند         | ممکن است هر دو گزینه فعال باشند؛ یکی را انتخاب کنید (venv **یا** کانتینر)|
| خطای 401 در OpenAI / خطاهای 429                   | مقدار `OPENAI_API_KEY` را بررسی کنید / و محدودیت‌های نرخ درخواست را بررسی کنید.             |
| Conda نمی‌تواند نسخهٔ درخواستی Python را پیدا کند    | نسخه‌های موجود در کانال انتخاب‌شده را بررسی کنید یا برای نسخهٔ Python.org از گزینهٔ الف استفاده کنید. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->