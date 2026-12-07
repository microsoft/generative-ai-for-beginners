# شروع کار با این دوره

بسیار هیجان‌زده‌ایم که این دوره را شروع می‌کنید و می‌بینید با الهام از هوش مصنوعی مولد چه چیزهایی می‌توانید بسازید!

برای کمک به موفقیت شما، این صفحه مراحل راه‌اندازی، الزامات فنی و روش‌های دریافت کمک در صورت نیاز را توضیح می‌دهد.

## مراحل راه‌اندازی

برای شروع این دوره، باید مراحل زیر را تکمیل کنید.

### 1. از این مخزن یک fork ایجاد کنید

[از کل این مخزن یک fork ایجاد کنید](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) و آن را به حساب GitHub خود اضافه کنید تا بتوانید کدها را تغییر دهید و چالش‌ها را تکمیل کنید. همچنین می‌توانید [به (🌟) این مخزن ستاره بدهید](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) تا پیدا کردن آن و مخازن مرتبط آسان‌تر شود.

### 2. یک codespace ایجاد کنید

برای جلوگیری از مشکلات وابستگی هنگام اجرای کد، توصیه می‌کنیم این دوره را در یک [GitHub Codespaces اجرا کنید](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

در fork خود: **Code -> Codespaces -> New on main**

![کادر محاوره‌ای حاوی دکمه‌های ایجاد codespace](../../../translated_images/fa/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 افزودن یک secret برای مثال‌های OpenAI

1. ⚙️ نماد چرخ‌دنده -> Command Pallete-> Codespaces : Manage user secret -> یک secret جدید اضافه کنید.
2. نام را بگذارید OPENAI_API_KEY، کلید خود را جای‌گذاری و ذخیره کنید.

برای [درس 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)، از مرحله کلید API صرف‌نظر کنید. نمونه‌های Python و .NET این درس از ورود با Microsoft Entra ID در یک پروژه Foundry استفاده می‌کنند. تنظیمات وابستگی‌ها و محیط مربوط به همان درس، از جمله Python 3.11 یا جدیدتر یا .NET 8 SDK یا جدیدتر را دنبال کنید.

### 3. گام بعدی چیست؟

| می‌خواهم…          | برو به…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| درس 1 را شروع کنم      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| آفلاین کار کنم        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| یک ارائه‌دهنده LLM راه‌اندازی کنم | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| با دیگر یادگیرندگان آشنا شوم | [به Discord ما بپیوندید](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## عیب‌یابی


| نشانه                                   | راه‌حل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| ساخت کانتینر متوقف شده است > 10 دقیقه            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | ترمینال متصل نشده است؛ کلیک کنید **+** ➜ *bash*                    |
| `401 Unauthorized` از OpenAI            | اشتباه / منقضی‌شده `OPENAI_API_KEY`                                |
| VS Code پیام «Dev container mounting…» را نشان می‌دهد   | زبانه مرورگر را بازخوانی کنید؛ اتصال Codespaces گاهی قطع می‌شود   |
| هسته نوت‌بوک وجود ندارد                   | منوی نوت‌بوک ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   سیستم‌های مبتنی بر Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **ویرایش فایل `.env` را انجام دهید**: فایل `.env` را در یک ویرایشگر متن باز کنید (برای مثال، VS Code، Notepad++ یا هر ویرایشگر دیگر). خطوط زیر را به فایل اضافه کنید و مقادیر جای‌نگهدار را با نقطه پایانی و کلید واقعی Microsoft Foundry Models خود جایگزین کنید (برای اطلاع از نحوه دریافت آن‌ها، به [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) مراجعه کنید):

   > **توجه:** از [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) برای مدل‌های میزبانی‌شده استفاده کنید. [درس 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) به‌جای کلیدهای API مدل از Microsoft Entra ID استفاده می‌کند؛ تنظیمات مربوط به همان درس را دنبال کنید.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **فایل را ذخیره کنید**: تغییرات را ذخیره کنید و ویرایشگر متن را ببندید.

5. **نصب `python-dotenv`**: اگر هنوز نصب نکرده‌اید، باید بسته `python-dotenv` را نصب کنید تا متغیرهای محیطی از فایل `.env` در برنامه Python شما بارگذاری شوند. می‌توانید آن را با دستور زیر نصب کنید `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **بارگذاری متغیرهای محیطی در اسکریپت Python**: در اسکریپت Python خود، از بسته `python-dotenv` برای بارگذاری متغیرهای محیطی از فایل `.env` استفاده کنید:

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

تمام شد! شما با موفقیت یک فایل `.env` ایجاد کردید، اطلاعات احراز هویت Microsoft Foundry Models خود را به آن افزودید و آن‌ها را در برنامه Python خود بارگذاری کردید.

## نحوه اجرای محلی روی رایانه

برای اجرای محلی مثال‌های Python، [Python را نصب کنید](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) و الزامات درس خود را بررسی کنید. درس 17 به Python 3.11 یا جدیدتر و وابستگی‌های خاص خود نیاز دارد؛ گزینه جایگزین .NET آن نیز به .NET 8 SDK یا جدیدتر نیاز دارد.

سپس برای استفاده از مخزن، باید آن را کلون کنید:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

پس از دریافت همه فایل‌ها، می‌توانید شروع کنید!

## مراحل اختیاری

### نصب Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) یک نصب‌کننده سبک برای نصب [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)، Python و چند بسته دیگر است.
خود Conda یک مدیر بسته است که راه‌اندازی و جابه‌جایی بین [**محیط‌های مجازی**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) و بسته‌های مختلف Python را آسان می‌کند. همچنین برای نصب بسته‌هایی که از طریق این ابزار در دسترس نیستند، مفید است: `pip`.

برای راه‌اندازی آن می‌توانید [راهنمای نصب MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) را دنبال کنید.

پس از نصب Miniconda، باید [مخزن](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (را کلون کنید، اگر قبلاً این کار را نکرده‌اید)

سپس باید یک محیط مجازی ایجاد کنید. برای این کار با Conda، یک فایل محیط جدید بسازید (_environment.yml_). اگر از Codespaces استفاده می‌کنید، آن را در پوشه `.devcontainer` ایجاد کنید، به این صورت: `.devcontainer/environment.yml`.

فایل محیط خود را با قطعه کد زیر پر کنید:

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

اگر هنگام استفاده از conda با خطا مواجه شدید، می‌توانید Microsoft AI Libraries را با دستور زیر در یک ترمینال به‌صورت دستی نصب کنید.

```
conda install -c microsoft azure-ai-ml
```

فایل محیط، وابستگی‌های موردنیاز ما را مشخص می‌کند. `<environment-name>` به نامی اشاره دارد که می‌خواهید برای محیط Conda خود استفاده کنید و `<python-version>` نسخه Python موردنظر شماست. برای درس 17، `3.11` یا نسخه جدیدتر را انتخاب کنید و به‌جای اتکا صرف به این محیط عمومی، الزامات خاص همان درس را نصب کنید.

پس از انجام این کار، می‌توانید با اجرای دستورات زیر در خط فرمان/ترمینال، محیط Conda خود را ایجاد کنید

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

اگر به مشکلی برخوردید، به [راهنمای محیط‌های Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) مراجعه کنید.

### استفاده از Visual Studio Code با افزونه پشتیبانی Python

توصیه می‌کنیم برای این دوره از ویرایشگر [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) با [افزونه پشتیبانی Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) نصب‌شده استفاده کنید. البته این صرفاً یک توصیه است و الزامی قطعی نیست

> **توجه**: با باز کردن مخزن دوره در VS Code، می‌توانید پروژه را در یک کانتینر راه‌اندازی کنید. این امکان به دلیل وجود پوشه [ویژه `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) در مخزن دوره است. بعداً بیشتر به این موضوع می‌پردازیم.

> **توجه**: پس از کلون کردن و باز کردن پوشه در VS Code، به‌طور خودکار نصب افزونه پشتیبانی Python به شما پیشنهاد می‌شود.

> **توجه**: اگر VS Code پیشنهاد داد مخزن را دوباره در یک کانتینر باز کنید، برای استفاده از نسخه محلی Python این درخواست را رد کنید.

### استفاده از Jupyter در مرورگر

همچنین می‌توانید با استفاده از [محیط Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) مستقیماً در مرورگر روی پروژه کار کنید. هم Jupyter کلاسیک و هم [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) محیط توسعه مناسبی با قابلیت‌هایی مانند تکمیل خودکار، برجسته‌سازی کد و غیره ارائه می‌دهند.

برای شروع Jupyter به‌صورت محلی، به ترمینال/خط فرمان بروید، به پوشه دوره وارد شوید و این دستور را اجرا کنید:

```bash
jupyter notebook
```

یا

```bash
jupyterhub
```

با این کار یک نمونه Jupyter اجرا می‌شود و نشانی دسترسی به آن در پنجره خط فرمان نمایش داده خواهد شد.

پس از باز کردن نشانی، باید نمای کلی دوره را ببینید و بتوانید به هر فایل `*.ipynb` بروید. برای مثال، `08-building-search-applications/python/oai-solution.ipynb`.

### اجرا در یک کانتینر

یک جایگزین برای راه‌اندازی همه‌چیز روی رایانه یا Codespace، استفاده از یک [کانتینر](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)است. پوشه ویژه `.devcontainer` در مخزن دوره به VS Code امکان می‌دهد پروژه را در یک کانتینر راه‌اندازی کند. خارج از Codespaces، این کار به نصب Docker نیاز دارد و راستش کمی زمان‌بر است؛ بنابراین آن را فقط به افرادی توصیه می‌کنیم که تجربه کار با کانتینرها را دارند.

یکی از بهترین روش‌ها برای حفظ امنیت کلیدهای API هنگام استفاده از GitHub Codespaces، استفاده از Codespace Secrets است. برای کسب اطلاعات بیشتر، [راهنمای مدیریت secrets در Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) را دنبال کنید.


## درس‌ها و الزامات فنی

این دوره شامل درس‌های «یادگیری» برای توضیح مفاهیم هوش مصنوعی مولد و درس‌های «ساخت» با نمونه‌های عملی کد است که در صورت امکان به هر دو زبان **Python** و **TypeScript** ارائه شده‌اند.

برای درس‌های برنامه‌نویسی، از Azure OpenAI در Microsoft Foundry استفاده می‌کنیم. به یک اشتراک Azure و یک کلید API نیاز دارید. دسترسی آزاد است و نیازی به درخواست ندارد، بنابراین می‌توانید [یک منبع Microsoft Foundry ایجاد و یک مدل مستقر کنید](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) تا نقطه پایانی و کلید خود را دریافت کنید.

هر درس برنامه‌نویسی همچنین شامل یک فایل `README.md` است که می‌توانید کد و خروجی‌ها را بدون اجرای چیزی در آن مشاهده کنید.

## استفاده از سرویس Azure OpenAI برای اولین بار

اگر برای اولین بار با سرویس Azure OpenAI کار می‌کنید، لطفاً راهنمای زیر را برای [ایجاد و استقرار یک منبع Azure OpenAI Service دنبال کنید.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## استفاده از OpenAI API برای اولین بار

اگر برای اولین بار با OpenAI API کار می‌کنید، لطفاً راهنمای زیر را برای [ایجاد و استفاده از رابط دنبال کنید.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## با دیگر یادگیرندگان آشنا شوید

ما در [سرور رسمی Discord جامعه هوش مصنوعی](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) کانال‌هایی برای آشنایی با دیگر یادگیرندگان ایجاد کرده‌ایم. این فرصتی عالی برای ارتباط با کارآفرینان، سازندگان، دانشجویان و هر فرد هم‌فکری است که می‌خواهد مهارت خود را در هوش مصنوعی مولد ارتقا دهد.

[![به کانال Discord بپیوندید](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

تیم پروژه نیز برای کمک به یادگیرندگان در این سرور Discord حضور خواهد داشت.

## مشارکت

این دوره یک پروژه متن‌باز است. اگر مواردی برای بهبود یا مشکلاتی مشاهده کردید، لطفاً یک [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ایجاد کنید یا یک [issue در GitHub ثبت کنید](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

تیم پروژه تمام مشارکت‌ها را پیگیری خواهد کرد. مشارکت در پروژه‌های متن‌باز راهی عالی برای پیشرفت حرفه‌ای در حوزه هوش مصنوعی مولد است.

بیشتر مشارکت‌ها مستلزم موافقت شما با توافق‌نامه مجوز مشارکت‌کننده (CLA) هستند؛ با این توافق اعلام می‌کنید که حق واگذاری حقوق استفاده از مشارکت خود را دارید و این حقوق را به ما اعطا می‌کنید. برای جزئیات، به [وب‌سایت توافق‌نامه مجوز مشارکت‌کننده، CLA مراجعه کنید](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

مهم: هنگام ترجمه متن‌های این مخزن، لطفاً از ترجمه ماشینی استفاده نکنید. ما ترجمه‌ها را با کمک جامعه بررسی خواهیم کرد؛ بنابراین فقط برای ترجمه به زبان‌هایی که در آن‌ها مهارت دارید داوطلب شوید.

هنگامی که یک pull request ارسال می‌کنید، یک CLA-bot به‌طور خودکار تشخیص می‌دهد که آیا باید CLA ارائه کنید یا خیر و PR را به شکل مناسب علامت‌گذاری می‌کند (برای مثال با برچسب یا نظر). کافی است دستورالعمل‌های ارائه‌شده توسط ربات را دنبال کنید. برای تمام مخازنی که از CLA ما استفاده می‌کنند، فقط یک بار لازم است این کار را انجام دهید.

این پروژه [آیین‌نامه رفتار متن‌باز Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)را پذیرفته است. برای اطلاعات بیشتر، پرسش‌های متداول آیین‌نامه رفتار را بخوانید یا برای طرح پرسش‌ها و نظرات دیگر با [ایمیل opencode](mailto:opencode@microsoft.com) تماس بگیرید.

## بیایید شروع کنیم

اکنون که مراحل لازم برای گذراندن این دوره را تکمیل کرده‌اید، بیایید با [مقدمه‌ای بر هوش مصنوعی مولد و LLMها شروع کنیم](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->