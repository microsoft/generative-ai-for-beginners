# راه‌اندازی محلی 🖥️

**اگر ترجیح می‌دهید همه چیز را روی لپ‌تاپ خود اجرا کنید، از این راهنما استفاده کنید.**   
دو مسیر پیش رو دارید: **(A) پایتون بومی + محیط مجازی** یا **(B) کانتینر توسعه VS Code با Docker**.  
هر کدام را که برایتان آسان‌تر است انتخاب کنید—هر دو به درس‌های یکسانی منتهی می‌شوند.

## 1.  پیش‌نیازها

| ابزار               | نسخه / توضیحات                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 به بالا (دریافت از <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) برای نمونه‌های TypeScript در درس‌های ۶ تا ۹ و ۱۱ |
| **Git**            | آخرین نسخه (همراه Xcode / Git for Windows / مدیر بسته لینوکس ارائه می‌شود)                   |
| **VS Code**        | اختیاری اما توصیه‌شده <https://code.visualstudio.com>                             |
| **Docker Desktop** | *فقط* برای گزینه B. نصب رایگان: <https://docs.docker.com/desktop/>                |

> 💡 **نکته** – ابزارها را در ترمینال بررسی کنید:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

برای نمونه‌های TypeScript، پیش از نصب وابستگی‌ها `node --version` را بررسی کنید. در پوشه هر نمونه، `npm ci`، `npm run build` و `npm start` را اجرا کنید. کامپایلر TypeScript 5 همراه پروژه را حفظ کنید: نمونه‌ها از `ts-node` استفاده می‌کنند که به یک API کامپایلر نیاز دارد که TypeScript 7 ارائه نمی‌کند.

## 2.  گزینه A – پایتون بومی (سریع‌ترین روش)

### گام 1  این مخزن را کلون کنید

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### گام 2 یک محیط مجازی بسازید و فعال کنید

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ اعلان خط فرمان اکنون باید با (.venv) شروع شود—یعنی داخل محیط مجازی هستید.

### گام 3 وابستگی‌ها را نصب کنید

```bash
pip install -r requirements.txt
```

به بخش ۳ درباره [کلیدهای API](#3-add-your-api-keys) بروید

## 2. گزینه B – کانتینر توسعه VS Code (Docker)

ما این مخزن و دوره را با یک [کانتینر توسعه](https://containers.dev?WT.mc_id=academic-105485-koreyst) راه‌اندازی کرده‌ایم که دارای یک محیط اجرایی عمومی با قابلیت پشتیبانی از توسعه با Python3، .NET، Node.js و Java است. پیکربندی مربوطه در فایل `devcontainer.json` واقع در پوشه `.devcontainer/` در ریشه این مخزن تعریف شده است.

>**چرا این گزینه را انتخاب کنیم؟**
>محیطی یکسان با Codespaces؛ بدون تفاوت در وابستگی‌ها.

### گام 0 ابزارهای اضافی را نصب کنید

Docker Desktop – بررسی کنید که ```docker --version``` کار می‌کند.
افزونه VS Code Remote – Containers (شناسه: ms-vscode-remote.remote-containers).

### گام 1 مخزن را در VS Code باز کنید

File ▸ Open Folder…  → generative-ai-for-beginners

VS Code پوشه .devcontainer/ را تشخیص می‌دهد و پیامی نمایش می‌دهد.

### گام 2 در کانتینر دوباره باز کنید

روی «Reopen in Container» کلیک کنید. Docker ایمیج را می‌سازد (بار اول حدود ۳ دقیقه).
وقتی اعلان ترمینال ظاهر شد، داخل کانتینر هستید.

## 2.  گزینه C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) یک نصب‌کننده سبک برای نصب [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)، Python و چند بسته دیگر است.
خود Conda یک مدیر بسته است که راه‌اندازی و جابه‌جایی بین [**محیط‌های مجازی**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) و بسته‌های مختلف Python را آسان می‌کند. همچنین برای نصب بسته‌هایی که از طریق `pip` در دسترس نیستند، کاربرد دارد.

### گام 0  Miniconda را نصب کنید

برای راه‌اندازی آن، [راهنمای نصب MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) را دنبال کنید.

```bash
conda --version
```

### گام 1 یک محیط مجازی بسازید

یک فایل محیط جدید (*environment.yml*) بسازید. اگر با استفاده از Codespaces مراحل را دنبال می‌کنید، آن را در پوشه `.devcontainer` بسازید، یعنی `.devcontainer/environment.yml`.

### گام 2  فایل محیط خود را تکمیل کنید

قطعه زیر را به  `environment.yml` خود اضافه کنید

```yml
name: <environment-name>
channels:
 - defaults
 - microsoft
dependencies:
- python=<python-version>
- openai
- python-dotenv
- pip
- pip:
    - azure-ai-ml

```

### گام 3 محیط Conda خود را بسازید

دستورهای زیر را در خط فرمان/ترمینال خود اجرا کنید

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

اگر با مشکلی مواجه شدید، به [راهنمای محیط‌های Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) مراجعه کنید.

## 2  گزینه D – Jupyter کلاسیک / Jupyter Lab (در مرورگر شما)

> **این گزینه برای چه کسانی است؟**  
> هر کسی که رابط کلاسیک Jupyter را دوست دارد یا می‌خواهد نوت‌بوک‌ها را بدون VS Code اجرا کند.  

### گام 1  مطمئن شوید Jupyter نصب شده است

برای راه‌اندازی Jupyter به‌صورت محلی، به ترمینال/خط فرمان بروید، وارد پوشه دوره شوید و اجرا کنید:

```bash
jupyter notebook
```

یا

```bash
jupyterhub
```

با این کار یک نمونه Jupyter راه‌اندازی می‌شود و نشانی دسترسی به آن در پنجره خط فرمان نمایش داده می‌شود.

پس از باز کردن نشانی، باید نمای کلی دوره را ببینید و بتوانید به هر فایل `*.ipynb` بروید. برای مثال، `08-building-search-applications/python/oai-solution.ipynb`.

## 3. کلیدهای API خود را اضافه کنید

حفظ امنیت کلیدهای API هنگام ساخت هر نوع برنامه‌ای مهم است. توصیه می‌کنیم هیچ کلید API را مستقیماً در کد خود ذخیره نکنید. ثبت این اطلاعات در یک مخزن عمومی می‌تواند به مشکلات امنیتی و حتی هزینه‌های ناخواسته در صورت استفاده توسط فردی مخرب منجر شود.
در ادامه راهنمایی گام‌به‌گام برای ساخت فایل `.env` برای Python و افزودن اطلاعات اعتبارسنجی Microsoft Foundry Models آمده است:

> **نکته:** این راهنما از [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) استفاده می‌کند. [درس ۱۷](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) به Python 3.11 یا بالاتر نیاز دارد و به‌جای کلیدهای API مدل از احراز هویت Microsoft Entra ID استفاده می‌کند؛ مراحل راه‌اندازی همان درس را دنبال کنید. ترجیح می‌دهید کاملاً آفلاین کار کنید؟ [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) را ببینید.

1. **به پوشه پروژه خود بروید**: ترمینال یا خط فرمان خود را باز کنید و به پوشه ریشه پروژه، جایی که می‌خواهید فایل `.env` را بسازید، بروید.

   ```bash
   cd path/to/your/project
   ```

2. **فایل `.env` را بسازید**: از ویرایشگر متن دلخواه خود برای ساخت یک فایل جدید با نام `.env` استفاده کنید. اگر از خط فرمان استفاده می‌کنید، می‌توانید از `touch` (در سیستم‌های مبتنی بر Unix) یا `echo` (در Windows) استفاده کنید:

   سیستم‌های مبتنی بر Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **فایل `.env` را ویرایش کنید**: فایل `.env` را در یک ویرایشگر متن (مانند VS Code، Notepad++ یا هر ویرایشگر دیگری) باز کنید. خطوط زیر را به فایل اضافه کنید و مقادیر جایگزین را با نقطه پایانی واقعی پروژه Microsoft Foundry و کلید API خود جایگزین کنید:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **فایل را ذخیره کنید**: تغییرات را ذخیره کنید و ویرایشگر متن را ببندید.

5. **`python-dotenv` را نصب کنید**: اگر هنوز این کار را نکرده‌اید، باید بسته `python-dotenv` را نصب کنید تا متغیرهای محیطی را از فایل `.env` در برنامه Python خود بارگذاری کنید. می‌توانید آن را با استفاده از `pip` نصب کنید:

   ```bash
   pip install python-dotenv
   ```

6. **متغیرهای محیطی را در اسکریپت Python خود بارگذاری کنید**: در اسکریپت Python خود، از بسته `python-dotenv` برای بارگذاری متغیرهای محیطی از فایل `.env` استفاده کنید:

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

تمام شد! شما با موفقیت یک فایل `.env` ساختید، اطلاعات اعتبارسنجی Microsoft Foundry Models خود را اضافه کردید و آن‌ها را در برنامه Python خود بارگذاری کردید.

🔐 هرگز .env را کامیت نکنید—این فایل از قبل در .gitignore قرار دارد.
دستورالعمل‌های کامل ارائه‌دهندگان در [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) قرار دارند.

## 4. گام بعدی چیست؟

| می‌خواهم…          | بروید به…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| درس ۱ را شروع کنم      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| یک ارائه‌دهنده LLM راه‌اندازی کنم | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| با دیگر یادگیرندگان آشنا شوم | [به Discord ما بپیوندید](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. عیب‌یابی

| مشکل                                   | راه‌حل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python را به PATH اضافه کنید یا پس از نصب ترمینال را دوباره باز کنید            |
| `pip` نمی‌تواند فایل‌های wheel را بسازد (Windows)       | `pip install --upgrade pip setuptools wheel` سپس دوباره تلاش کنید.        |
| `ModuleNotFoundError: dotenv`             | `pip install -r requirements.txt` را اجرا کنید (محیط نصب نشده است).   |
| شکست ساخت Docker با خطای *No space left*        | Docker Desktop ▸ *Settings* ▸ *Resources* → حجم دیسک را افزایش دهید. |
| VS Code مدام درخواست باز کردن مجدد می‌دهد         | ممکن است هر دو گزینه فعال باشند؛ یکی را انتخاب کنید (venv **یا** کانتینر)|
| خطاهای 401 / 429 در OpenAI                   | مقدار `OPENAI_API_KEY` / محدودیت نرخ درخواست را بررسی کنید.             |
| خطاها هنگام استفاده از Conda                        | کتابخانه‌های هوش مصنوعی Microsoft را با استفاده از `conda install -c microsoft azure-ai-ml` نصب کنید|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->