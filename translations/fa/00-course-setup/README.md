# شروع کار با این دوره

بسیار هیجان‌زده‌ایم که این دوره را شروع کنید و ببینید هوش مصنوعی مولد شما را به ساخت چه چیزهایی الهام می‌بخشد!

برای اطمینان از موفقیت شما، این صفحه مراحل راه‌اندازی، الزامات فنی و راه‌های دریافت کمک در صورت نیاز را شرح می‌دهد.

## مراحل راه‌اندازی

برای شروع این دوره، باید مراحل زیر را انجام دهید.

### ۱. این مخزن را فورک کنید

[کل این مخزن را فورک کنید](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) تا بتوانید آن را به حساب GitHub خود منتقل کنید، کدها را تغییر دهید و چالش‌ها را انجام دهید. همچنین می‌توانید [به این مخزن ستاره بدهید (🌟) این مخزن](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) تا پیدا کردن آن و مخازن مرتبط آسان‌تر شود.

### ۲. یک Codespace ایجاد کنید

برای جلوگیری از بروز مشکلات وابستگی هنگام اجرای کد، توصیه می‌کنیم این دوره را در [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

در نسخه فورک‌شده‌تان: **کد -> Codespaces -> جدید در main**

![پنجره‌ای که دکمه‌های ایجاد یک codespace را نشان می‌دهد](../../../translated_images/fa/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### ۲.۱ افزودن یک secret برای نمونه‌های OpenAI

1. ⚙️ نماد چرخ‌دنده -> پالت فرمان-> Codespaces : مدیریت secretهای کاربر -> یک secret جدید اضافه کنید.
2. نام OPENAI_API_KEY، کلیدتان را جای‌گذاری کنید و روی Save بزنید.

برای [درس ۱۷](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)، از این مرحلهٔ کلید API بگذرید. نمونه‌های Python و .NET آن از ورود با Microsoft Entra ID و یک پروژهٔ Foundry استفاده می‌کنند. مراحل وابستگی‌ها و راه‌اندازی محیطِ مخصوص همان درس را دنبال کنید؛ از جمله Python 3.12 یا بالاتر (نسخهٔ پیشنهادی 3.14.11) یا .NET 8 SDK یا بالاتر.

### ۳. گام بعدی چیست؟

| می‌خواهم…          | رفتن به…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| شروع درس ۱      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| کار آفلاین        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| راه‌اندازی یک ارائه‌دهندهٔ LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| آشنایی با دیگر یادگیرندگان | [به Discord ما بپیوندید](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## عیب‌یابی


| نشانه                                   | راه‌حل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| ساخت کانتینر متوقف شده است > ۱۰ دقیقه            | **Codespaces ➜ «بازسازی کانتینر»”**                            |
| `python: command not found`               | ترمینال متصل نشد؛ کلیک کنید **+** ➜ *bash*                    |
| `401 Unauthorized` از OpenAI            | نادرست / منقضی‌شده `OPENAI_API_KEY`                                |
| در VS Code پیام «Dev container mounting…» نمایش داده می‌شود   | زبانهٔ مرورگر را تازه‌سازی کنید—گاهی Codespaces اتصال را از دست می‌دهد   |
| هستهٔ Notebook پیدا نشد                   | منوی Notebook ➜ **Kernel ▸ انتخاب هسته ▸ Python 3**           |

   سیستم‌های مبتنی بر Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **فایل `.env` را ویرایش کنید**: فایل `.env` را در یک ویرایشگر متن باز کنید (برای مثال، VS Code، Notepad++ یا هر ویرایشگر دیگری). خطوط زیر را به فایل اضافه کنید و جای‌نگهدارها را با نقطهٔ پایانی و کلید واقعی Microsoft Foundry Models خود جایگزین کنید (را ببینید [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) تا بدانید چگونه این موارد را دریافت کنید):

   > **نکته:** از [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) برای مدل‌های میزبانی‌شده استفاده کنید. [درس ۱۷](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) به‌جای کلیدهای API مدل از Microsoft Entra ID استفاده می‌کند؛ مراحل راه‌اندازی اختصاصی همان درس را دنبال کنید.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **فایل را ذخیره کنید**: تغییرات را ذخیره کنید و ویرایشگر متن را ببندید.

5. **نصب `python-dotenv`**: اگر هنوز این کار را نکرده‌اید، باید `python-dotenv` بسته را نصب کنید تا متغیرهای محیطی از فایل `.env` را در برنامهٔ Python شما بارگیری کند. می‌توانید آن را با استفاده از `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **بارگیری متغیرهای محیطی در اسکریپت Python**: در اسکریپت Python خود، از بستهٔ `python-dotenv` برای بارگیری متغیرهای محیطی از فایل `.env` استفاده کنید:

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

همین!! شما با موفقیت یک فایل `.env` ایجاد کرده‌اید، اطلاعات کاربری Microsoft Foundry Models خود را به آن افزوده‌اید و آن‌ها را در برنامهٔ Python خود بارگیری کرده‌اید.

## نحوهٔ اجرای محلی روی رایانه

برای اجرای نمونه‌های Python به‌صورت محلی، [Python 3.14.11 را نصب کنید](https://www.python.org/downloads/release/python-31411/) و راهنمای [راه‌اندازی محلی](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)را دنبال کنید. حداقل نسخهٔ موردنیاز دوره Python 3.12 است. درس ۱۷ وابستگی‌های مخصوص خود را دارد؛ گزینهٔ .NET آن به .NET 8 SDK یا بالاتر نیاز دارد.

سپس برای استفاده از مخزن، باید آن را کلون کنید:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

پس از دریافت همه‌چیز، می‌توانید شروع کنید!

## مراحل اختیاری

### نصب Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) یک نصب‌کنندهٔ کم‌حجم برای نصب [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)، Python و چند بسته است.
خود Conda یک مدیر بسته است که راه‌اندازی و جابه‌جایی میان محیط‌های مختلف Python [**مجازی**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) و بسته‌ها را آسان می‌کند. همچنین برای نصب بسته‌هایی که از طریق `pip`.

در دسترس نیستند، مفید است. می‌توانید راهنمای [نصب MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) را برای راه‌اندازی آن دنبال کنید.

پس از نصب Miniconda، باید مخزن [را کلون کنید](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (اگر قبلاً این کار را نکرده‌اید)

از فایل `.devcontainer/environment.yml` ارائه‌شده استفاده کنید. این فایل جدیدترین نسخهٔ Python را انتخاب می‌کند
3.14 که در کانال `defaults` Conda در دسترس است:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

انتشارهای Conda ممکن است از Python.org عقب بمانند. برای استفاده از نسخهٔ دقیق Python 3.14.11،
گزینهٔ نصب بومی Python را در [راهنمای راه‌اندازی محلی](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
دنبال کنید. برای درسی که فایل نیازمندی‌های مخصوص خود را دارد، محیطی جداگانه ایجاد کنید و
آن نیازمندی‌ها را نصب کنید تا پشته‌های SDK با هم مخلوط نشوند.

پس از انجام این کار، می‌توانید با اجرای فرمان‌های زیر در خط فرمان، محیط Conda خود را ایجاد کنید/ترمینال

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

اگر با مشکلی مواجه شدید، به راهنمای [محیط‌های Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) مراجعه کنید.

### استفاده از Visual Studio Code به‌همراه افزونهٔ پشتیبانی از Python

توصیه می‌کنیم برای این دوره از ویرایشگر [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) به‌همراه افزونهٔ [پشتیبانی از Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) استفاده کنید. البته این صرفاً یک پیشنهاد است و الزام قطعی محسوب نمی‌شود

> **نکته**: با باز کردن مخزن دوره در VS Code، این امکان را دارید که پروژه را در یک کانتینر راه‌اندازی کنید. دلیلش وجود [پوشهٔ ویژهٔ `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) در مخزن دوره است. در ادامه بیشتر دربارهٔ آن توضیح می‌دهیم.

> **نکته**: پس از کلون کردن و باز کردن پوشه در VS Code، این برنامه به‌طور خودکار پیشنهاد می‌کند افزونه‌ای برای پشتیبانی از Python نصب کنید.

> **نکته**: اگر VS Code پیشنهاد کرد مخزن را دوباره در یک کانتینر باز کنید، برای استفاده از نسخهٔ Python نصب‌شده به‌صورت محلی، این پیشنهاد را رد کنید.

### استفاده از Jupyter در مرورگر

همچنین می‌توانید روی پروژه با استفاده از محیط [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) در خود مرورگرتان کار کنید. Jupyter کلاسیک و [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) هر دو محیط توسعهٔ بسیار مناسبی با قابلیت‌هایی مانند تکمیل خودکار، برجسته‌سازی کد و غیره فراهم می‌کنند.

برای اجرای Jupyter به‌صورت محلی، به ترمینال بروید/به خط فرمان بروید، به پوشهٔ دوره پیمایش کنید و فرمان زیر را اجرا کنید:

```bash
jupyter notebook
```

یا

```bash
jupyterhub
```

با این کار یک نمونهٔ Jupyter اجرا می‌شود و نشانی اینترنتی دسترسی به آن در پنجرهٔ خط فرمان نمایش داده خواهد شد.

پس از باز کردن نشانی اینترنتی، باید نمای کلی دوره را ببینید و بتوانید به هر `*.ipynb` فایلی بروید. برای مثال، `08-building-search-applications/python/oai-solution.ipynb`.

### اجرا در کانتینر

به‌جای راه‌اندازی همه‌چیز روی رایانه یا Codespace خود، می‌توانید از یک [کانتینر](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)استفاده کنید. پوشهٔ ویژهٔ `.devcontainer` در مخزن دوره به VS Code امکان می‌دهد پروژه را در یک کانتینر راه‌اندازی کند. خارج از Codespaces، برای این کار باید Docker را نصب کنید و راستش کمی دردسر دارد؛ بنابراین این روش را فقط به کسانی توصیه می‌کنیم که تجربهٔ کار با کانتینرها را دارند.

یکی از بهترین راه‌ها برای امن نگه‌داشتن کلیدهای API هنگام استفاده از GitHub Codespaces، استفاده از Codespace Secrets است. برای کسب اطلاعات بیشتر، لطفاً راهنمای [مدیریت secrets در Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) را دنبال کنید.


## درس‌ها و الزامات فنی

این دوره شامل درس‌های «یادگیری» است که مفاهیم هوش مصنوعی مولد را توضیح می‌دهند و درس‌های «ساخت» که نمونه‌کدهای عملی را در هر دو زبان **Python** و **TypeScript** در صورت امکان ارائه می‌کنند.

برای درس‌های برنامه‌نویسی، از Azure OpenAI در Microsoft Foundry استفاده می‌کنیم. به اشتراک Azure و یک کلید API نیاز دارید. دسترسی آزاد است و نیازی به درخواست ندارد؛ بنابراین می‌توانید [یک منبع Microsoft Foundry ایجاد کنید و یک مدل را مستقر کنید](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) تا نقطهٔ پایانی و کلید خود را دریافت کنید.

هر درس برنامه‌نویسی همچنین شامل یک فایل `README.md` است که می‌توانید کد و خروجی‌ها را بدون اجرای چیزی در آن ببینید.

## نخستین استفاده از سرویس Azure OpenAI

اگر نخستین بار است که با سرویس Azure OpenAI کار می‌کنید، لطفاً این راهنما را برای آشنایی با نحوهٔ [ایجاد و استقرار یک منبع سرویس Azure OpenAI دنبال کنید.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## نخستین استفاده از API مربوط به OpenAI

اگر نخستین بار است که با API مربوط به OpenAI کار می‌کنید، لطفاً راهنمای نحوهٔ [ایجاد و استفاده از رابط را دنبال کنید.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## آشنایی با دیگر یادگیرندگان

ما در سرور رسمی [Discord انجمن هوش مصنوعی](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) کانال‌هایی برای آشنایی با دیگر یادگیرندگان ایجاد کرده‌ایم. این راهی عالی برای شبکه‌سازی با کارآفرینان، سازندگان، دانشجویان و هر کسی است که می‌خواهد در زمینهٔ هوش مصنوعی مولد پیشرفت کند.

[![پیوستن به کانال Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

تیم پروژه نیز برای کمک به یادگیرندگان در این سرور Discord حضور خواهد داشت.

## مشارکت

این دوره یک ابتکار متن‌باز است. اگر مواردی برای بهبود یا مشکلی مشاهده کردید، لطفاً یک [درخواست ادغام](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ایجاد کنید یا یک [مشکل در GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

ثبت کنید. تیم پروژه همهٔ مشارکت‌ها را پیگیری خواهد کرد. مشارکت در پروژه‌های متن‌باز راهی فوق‌العاده برای ساختن مسیر شغلی‌تان در هوش مصنوعی مولد است.

برای بیشتر مشارکت‌ها لازم است با یک توافق‌نامهٔ مجوز مشارکت‌کنندگان ((CLA)) موافقت کنید؛ در این توافق اعلام می‌کنید که حق واگذاری مجوز استفاده از مشارکتتان را دارید و واقعاً این مجوز را به ما می‌دهید. برای جزئیات، به [وب‌سایت توافق‌نامهٔ مجوز مشارکت‌کنندگان (CLA)](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

مهم: هنگام ترجمهٔ متن در این مخزن، لطفاً از ترجمهٔ ماشینی استفاده نکنید. ترجمه‌ها را از طریق انجمن بررسی خواهیم کرد؛ بنابراین لطفاً فقط برای ترجمه به زبان‌هایی داوطلب شوید که در آن‌ها مهارت دارید.

هنگام ارسال درخواست ادغام، یک ربات CLA به‌طور خودکار بررسی می‌کند که آیا لازم است CLA ارائه دهید یا نه و برچسب مناسب را به درخواست ادغام اضافه می‌کند (برای مثال، برچسب یا نظر). کافی است دستورالعمل‌های ربات را دنبال کنید. این کار را فقط یک‌بار در همهٔ مخازنی که از CLA ما استفاده می‌کنند انجام می‌دهید.

این پروژه از [آیین‌نامهٔ رفتار متن‌باز Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)پیروی می‌کند. برای اطلاعات بیشتر، پرسش‌های متداول آیین‌نامهٔ رفتار را بخوانید یا با [ایمیل opencode](mailto:opencode@microsoft.com) تماس بگیرید و پرسش‌ها یا دیدگاه‌های دیگر خود را مطرح کنید.

## بیایید شروع کنیم

حالا که مراحل لازم برای گذراندن این دوره را انجام داده‌اید، بیایید با دریافت یک [مقدمه‌ای بر هوش مصنوعی مولد و LLMها](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->