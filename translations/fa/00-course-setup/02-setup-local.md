# راه‌اندازی محلی 🖥️

**اگر ترجیح می‌دهید همه‌چیز را روی لپ‌تاپ خودتان اجرا کنید، از این راهنما استفاده کنید.**   
دو مسیر پیش رو دارید: **(A) پایتون بومی + محیط مجازی** یا **(B) کانتینر توسعهٔ VS Code با Docker**.  
هرکدام را که آسان‌تر می‌دانید انتخاب کنید؛ هر دو به درس‌های یکسانی می‌رسند.

**کد محلی و استنتاج محلی متفاوت‌اند.** گزینه‌های زیر ابزارهای دوره را
روی دستگاه شما نصب می‌کنند؛ مثال‌های ابری همچنان به ارائه‌دهندهٔ مربوطه نیاز دارند. برای استنتاج روی دستگاه،
از محیط بومی و [عیب‌یابی Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
استفاده کنید. Codespaces نمی‌تواند به نشانی loopback لپ‌تاپ شما دسترسی پیدا کند و
`localhost` به آن کانتینر اشاره می‌کند، نه به دستگاه میزبان.

## ۱. پیش‌نیازها

| ابزار               | نسخه / یادداشت‌ها                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) توصیه می‌شود؛ حداقل نسخهٔ Python 3.12 است |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) برای نمونه‌های TypeScript در درس‌های ۶ تا ۹ و ۱۱ |
| **Git**            | آخرین نسخه (همراه با Xcode ارائه می‌شود / Git برای Windows / مدیر بستهٔ Linux)                   |
| **VS Code**        | اختیاری، اما توصیه‌شده <https://code.visualstudio.com>                             |
| **Docker Desktop** | *فقط* برای گزینهٔ B. نصب رایگان: <https://docs.docker.com/desktop/>                |

> 💡 **نکته** – ابزارها را در ترمینال بررسی کنید:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

برای نمونه‌های TypeScript، پیش از نصب وابستگی‌ها، `node --version` را بررسی کنید. در پوشهٔ هر نمونه، اجرا کنید `npm ci`, `npm run build`، و `npm start`را اجرا کنید. کامپایلر TypeScript 5 موجود را نگه دارید: نمونه‌ها از `ts-node`استفاده می‌کنند که به API کامپایلری نیاز دارد که TypeScript 7 ارائه نمی‌دهد.

پروژهٔ Python برای نسخهٔ 3.14 رفع اشکال و به‌روزرسانی‌های امنیتی ارائه می‌کند. نسخه‌های Python
3.12 و 3.13 همچنان به‌روزرسانی‌های امنیتی دریافت می‌کنند، اما برای شروع یک محیط جدید
توصیه نمی‌شوند. هنگام انتخاب مفسر، وضعیت نسخهٔ [Python](https://devguide.python.org/versions/)
را بررسی کنید.

به‌جای فرض اینکه نسخهٔ جدیدتر Python
برای هر درسی بسته دارد، با نسخهٔ توصیه‌شده شروع کنید. به‌ویژه، کتابخانهٔ FAISS مورد استفاده در درس ۲۰
به ساختی سازگار با نسخهٔ Python و سیستم‌عامل شما نیاز دارد.

## ۲. گزینهٔ A – Python بومی (سریع‌ترین)

### مرحلهٔ ۱: این مخزن را کلون کنید

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### مرحلهٔ ۲: یک محیط مجازی بسازید و فعال کنید

ابتدا اجرا کنید `python --version` تا بررسی کنید ترمینال شما از کدام مفسر استفاده می‌کند.
اگر محیطی موجود را به‌روزرسانی می‌کنید، به‌جای کپی‌کردن محیط قدیمی، با نصب Python جدید
یک محیط تازه بسازید. محیط مجازی
بسته‌های این دوره را از پروژه‌های دیگر جدا نگه می‌دارد.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ اکنون باید ابتدای اعلان با (.venv)شروع شود؛ یعنی داخل محیط هستید.

### مرحلهٔ ۳: وابستگی‌ها را نصب کنید

```bash
python -m pip install -r requirements.txt
python -m pip check
```

اگر درسی فایل `requirements.txt`مخصوص به خودش دارد، برای آن درس یک محیط مجازی جداگانه بسازید
و به‌جای آن، همان فایل را نصب کنید. این کار نسخه‌های SDK آن درس را کنار هم نگه می‌دارد؛
برای مثال، درس ۱۷ از پشتهٔ Agent Framework با نسخه‌های جداگانهٔ تثبیت‌شده استفاده می‌کند.

به بخش ۳ دربارهٔ [کلیدهای API](#3-add-your-api-keys)

## ۲. گزینهٔ B – کانتینر توسعهٔ VS Code (Docker)

این مخزن و دوره را با یک [کانتینر توسعه](https://containers.dev?WT.mc_id=academic-105485-koreyst) راه‌اندازی کرده‌ایم که ابزارهای .NET، Node.js و Java در تصویر Universal را نگه می‌دارد و Python 3.14.11 را انتخاب می‌کند. پیکربندی در `.devcontainer/devcontainer.json`قرار دارد. هنگام باز کردن یک نوت‌بوک، کرنل **Python (دورهٔ GenAI)** را انتخاب کنید.

>**چرا این گزینه را انتخاب کنیم?**
>محیطی یکسان با Codespaces؛ بدون تغییر ناخواستهٔ وابستگی‌ها.

### مرحلهٔ ۰: موارد اضافی را نصب کنید

مطمئن شوید که Docker Desktop ```docker --version``` کار می‌کند.
افزونهٔ VS Code Remote – Containers (شناسه: ms-vscode-remote.remote-containers).

### مرحلهٔ ۱: مخزن را در VS Code باز کنید

File ▸ Open Folder… → generative-ai-for-beginners

VS Code فایل .devcontainer را تشخیص می‌دهد/ و پیامی نمایش می‌دهد.

### مرحلهٔ ۲: در کانتینر بازگشایی کنید

روی «Reopen in Container» کلیک کنید. ساخت اولیه ممکن است چند دقیقه طول بکشد تا Python و بسته‌های دوره نصب شوند.
وقتی اعلان ترمینال ظاهر شد، داخل کانتینر هستید.

## ۲. گزینهٔ C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) یک نصب‌کنندهٔ سبک برای نصب [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)و Python، به‌همراه چند بسته است.
Conda خودش یک مدیر بسته است که راه‌اندازی و جابه‌جایی میان محیط‌های مجازی مختلف Python [**و بسته‌ها را آسان می‌کند. همچنین برای نصب بسته‌هایی که از طریق**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) در دسترس نیستند، مفید است. `pip`.

### مرحلهٔ ۰: Miniconda را نصب کنید

راهنمای نصب [MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) را دنبال کنید تا آن را راه‌اندازی کنید.

```bash
conda --version
```

### مرحلهٔ ۱: یک محیط مجازی بسازید

از فایل ارائه‌شدهٔ `.devcontainer/environment.yml` در ریشهٔ مخزن استفاده کنید.

### مرحلهٔ ۲: فایل محیط خود را تکمیل کنید

این فایل جدیدترین وصلهٔ Python 3.14 موجود در کانال `defaults`
را انتخاب می‌کند. بسته‌های Conda ممکن است دیرتر از نسخهٔ منتشرشده در Python.org در دسترس قرار گیرند؛ اگر فوراً به مفسر Python 3.14.11 نیاز دارید، از گزینهٔ A استفاده کنید.
را انتخاب کنید.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### مرحلهٔ ۳: محیط Conda خود را بسازید

دستورهای زیر را در ترمینال/خط فرمان

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

اجرا کنید. اگر با مشکلی روبه‌رو شدید، به راهنمای [محیط‌های Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) مراجعه کنید.

## ۲. گزینهٔ D – Jupyter کلاسیک / Jupyter Lab (در مرورگر شما)

> **این گزینه برای چه کسانی است؟?**  
> برای کسانی که رابط کلاسیک Jupyter را دوست دارند یا می‌خواهند نوت‌بوک‌ها را بدون VS Code اجرا کنند.  

### مرحلهٔ ۱: مطمئن شوید Jupyter نصب شده است

برای شروع Jupyter به‌صورت محلی، به ترمینال/خط فرمان بروید، به پوشهٔ دوره وارد شوید و دستور زیر را اجرا کنید:

```bash
jupyter notebook
```

یا

```bash
jupyterhub
```

این کار یک نمونهٔ Jupyter را راه‌اندازی می‌کند و نشانی دسترسی به آن در پنجرهٔ خط فرمان نمایش داده می‌شود.

پس از باز کردن نشانی، باید طرح کلی دوره را ببینید و بتوانید به هر `*.ipynb` فایلی بروید. برای مثال، `08-building-search-applications/python/oai-solution.ipynb`.

## ۳. کلیدهای API خود را اضافه کنید

هنگام ساخت هر نوع برنامه‌ای، حفظ امنیت کلیدهای API اهمیت دارد. توصیه می‌کنیم کلیدهای API را مستقیماً در کدتان ذخیره نکنید. ثبت این اطلاعات در یک مخزن عمومی می‌تواند به مشکلات امنیتی و حتی هزینه‌های ناخواسته منجر شود، اگر عامل مخربی از آن‌ها استفاده کند.
در اینجا راهنمای گام‌به‌گامی برای ساخت یک فایل `.env` برای Python و افزودن اطلاعات اعتبارنامهٔ Microsoft Foundry Models آمده است:

> **یادداشت:** این بخش مثال‌هایی را پیکربندی می‌کند که برای احراز هویت به کلید متکی هستند و از [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) استفاده می‌کنند. اگر منبع شما کلیدهای API را غیرفعال کرده است، فقط برای این دوره آن‌ها را فعال نکنید: از راه‌اندازی بدون کلید درس [۰۶](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) یا [درس ۱۷](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)استفاده کنید. Foundry Local به کلید ابری نیاز ندارد، اما برای دانلود اولیهٔ مدل/به اتصال شبکه نیاز است و مدت پشتیبانی پیش‌نمایش آن هنوز تأیید نشده است.

1. **به پوشهٔ پروژهٔ خود بروید**: ترمینال یا خط فرمان را باز کنید و به پوشهٔ ریشهٔ پروژه‌ای بروید که می‌خواهید فایل `.env` را در آن بسازید.

   ```bash
   cd path/to/your/project
   ```

2. **فایل `.env` را بسازید**: با ویرایشگر متن دلخواه خود، فایلی تازه با نام `.env`بسازید. اگر از خط فرمان استفاده می‌کنید، می‌توانید از `touch` (در سیستم‌های مبتنی بر Unix) یا از `echo` (در Windows):

   استفاده کنید:

   ```bash
   touch .env
   ```

   سیستم‌های مبتنی بر Unix:

   ```cmd
   echo . > .env
   ```

3. **فایل `.env` را ویرایش کنید**: فایل `.env` را در ویرایشگر متن باز کنید (برای مثال، VS Code، Notepad++ یا هر ویرایشگر دیگری). خط‌های زیر را به فایل اضافه کنید و جای‌نگهدارها را با نقطهٔ پایانی پروژه و کلید API واقعی Microsoft Foundry خود جایگزین کنید:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **فایل را ذخیره کنید**: تغییرات را ذخیره کنید و ویرایشگر متن را ببندید.

5. **نصب `python-dotenv`**: اگر هنوز این کار را نکرده‌اید، باید بستهٔ `python-dotenv` را نصب کنید تا متغیرهای محیطی از فایل `.env` در برنامهٔ Python شما بارگذاری شوند. می‌توانید آن را با دستور زیر نصب کنید: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **متغیرهای محیطی را در اسکریپت Python خود بارگذاری کنید**: در اسکریپت Python، از بستهٔ `python-dotenv` برای بارگذاری متغیرهای محیطی از فایل `.env` استفاده کنید:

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

همین بود!! شما با موفقیت یک فایل `.env` ساختید، اطلاعات اعتبارنامهٔ Microsoft Foundry Models را به آن افزودید و آن‌ها را در برنامهٔ Python خود بارگذاری کردید.

🔐 هرگز فایل .env را ثبت نکنید؛ این فایل از قبل در .gitignore قرار دارد.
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
| `python not found`                        | Python را به PATH اضافه کنید یا پس از نصب، ترمینال را دوباره باز کنید            |
| `pip` نمی‌توان wheelها را ساخت (Windows)       | `pip install --upgrade pip setuptools wheel` و سپس دوباره امتحان کنید.        |
| `ModuleNotFoundError: dotenv`             | اجرا کنید `pip install -r requirements.txt` (محیط نصب نشده بود).   |
| ساخت Docker ناموفق است *فضای خالی باقی نمانده*        | Docker Desktop ▸ *تنظیمات* ▸ *منابع* → اندازهٔ دیسک را افزایش دهید. |
| VS Code مدام درخواست بازگشایی می‌کند         | ممکن است هر دو گزینه را فعال کرده باشید؛ یکی را انتخاب کنید: (venv **یا** کانتینر)|
| خطای 401 در OpenAI / خطاهای 429                   | مقدار `OPENAI_API_KEY` را بررسی کنید / و محدودیت‌های نرخ درخواست را بررسی کنید.             |
| Conda نمی‌تواند نسخهٔ درخواستی Python را پیدا کند    | نسخه‌های موجود در کانال انتخاب‌شده را بررسی کنید یا برای انتشار Python.org از گزینهٔ A استفاده کنید. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->