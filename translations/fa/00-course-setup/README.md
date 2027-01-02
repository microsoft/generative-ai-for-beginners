# شروع به کار با این دوره

بسیار هیجان‌زده‌ایم که این دوره را آغاز کنید و ببینیم هوش مصنوعی مولد شما را به ساخت چه چیزهایی الهام می‌بخشد!

برای اطمینان از موفقیت شما، این صفحه مراحل راه‌اندازی، الزامات فنی و راه‌های دریافت کمک در صورت نیاز را شرح می‌دهد.

## مراحل راه‌اندازی

برای شروع این دوره، باید مراحل زیر را انجام دهید.

ابتدا انتخاب کنید که **مدل** شما کجا اجرا شود. اجرای پایتون روی لپ‌تاپتان
به‌طور خودکار درس را آفلاین نمی‌کند: نمونه‌های ابری همچنان درخواست‌هایی به
ارائه‌دهنده پیکربندی‌شدهٔ خود ارسال می‌کنند. پیش از انتخاب مدل یا پرداخت هزینهٔ استقرار، [راهنمای ارائه‌دهنده و چرخهٔ عمر](./03-providers.md?WT.mc_id=academic-105485-koreyst)
را بررسی کنید.

| هدف شما | نقطهٔ شروع |
| --- | --- |
| استفاده از مدل‌های ابری Microsoft Foundry | از [راه‌اندازی ارائه‌دهندهٔ ابری](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal)پیروی کنید. هر مدل به یک استقرار، روش احراز هویت مجاز و بررسی چرخهٔ عمر نیاز دارد. |
| استفاده از منبع Foundry با غیرفعال بودن کلیدهای API | از [نمونهٔ پایتون بدون کلید درس 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) یا راه‌اندازی مخصوص درس 17 استفاده کنید. نمونه‌های دیگر که مبتنی بر کلید هستند به سازگارکردن نیاز دارند؛ ورود به سیستم CLI به‌تنهایی روش احراز هویت آن‌ها را تغییر نمی‌دهد. |
| بررسی یک مدل دانلودشده روی دستگاه خودتان | از [عیب‌یابی متنی Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)پیروی کنید. این یک بررسی پیش‌نمایش اختیاری است، نه جایگزینی تأییدشده برای شش ماه به‌جای آزمایشگاه‌های ابری. آن را به‌صورت بومی و خارج از Codespaces اجرا کنید. |

### 1. این مخزن را فورک کنید

[کل این مخزن را فورک کنید](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) تا بتوانید کدها را تغییر دهید و چالش‌ها را انجام دهید. همچنین می‌توانید [به آن ستاره بدهید (🌟) به این مخزن](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) تا پیدا کردن آن و مخازن مرتبط آسان‌تر شود.

### 2. یک codespace ایجاد کنید

برای جلوگیری از هرگونه مشکل وابستگی هنگام اجرای کد، توصیه می‌کنیم این دوره را در [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

در فورک خود: **Code -> Codespaces -> New on main**

![پنجره‌ای که دکمه‌های ایجاد codespace را نشان می‌دهد](../../../translated_images/fa/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 افزودن یک secret برای نمونه‌های OpenAI

1. ⚙️ نماد چرخ‌دنده -> Command Palette-> Codespaces : Manage user secret -> افزودن یک secret جدید.
2. نام OPENAI_API_KEY، کلیدتان را جای‌گذاری کنید و روی Save بزنید.

برای [درس 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)، از این مرحلهٔ کلید API صرف‌نظر کنید. نمونه‌های Python و .NET آن با ورود به سیستم Microsoft Entra ID و یک پروژهٔ Foundry کار می‌کنند. راه‌اندازی وابستگی‌ها و محیط مختص درس را دنبال کنید؛ از جمله Python 3.12+ (3.14.11 توصیه می‌شود) یا SDK مربوط به .NET 8 یا جدیدتر.

### 3. مرحلهٔ بعد چیست؟

| می‌خواهم…          | رفتن به…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| شروع درس 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| کار آفلاین        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| راه‌اندازی یک ارائه‌دهندهٔ LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| آشنایی با دیگر فراگیران | [به Discord ما بپیوندید](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## عیب‌یابی


| نشانه                                   | راه‌حل                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| ساخت کانتینر گیر کرده است > 10 دقیقه            | **Codespaces ➜ «بازسازی کانتینر”**                            |
| `python: command not found`               | ترمینال متصل نشد؛ کلیک کنید **+** ➜ *bash*                    |
| `401 Unauthorized` از OpenAI            | نادرست / منقضی‌شده `OPENAI_API_KEY`                                |
| VS Code عبارت «Dev container mounting…» را نشان می‌دهد   | زبانهٔ مرورگر را تازه‌سازی کنید—گاهی Codespaces اتصال را از دست می‌دهد   |
| کرنل Notebook پیدا نشد                   | منوی Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   سیستم‌های مبتنی بر Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **فایل `.env` را ویرایش کنید**: فایل `.env` را در یک ویرایشگر متن باز کنید (مثلاً VS Code، Notepad++ یا هر ویرایشگر دیگری). خطوط زیر را به فایل اضافه کنید و جای‌نگهدارها را با نشانی endpoint و کلید واقعی Microsoft Foundry Models خود جایگزین کنید (برای اطلاعات بیشتر، [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) ببینید چگونه می‌توانید آن‌ها را دریافت کنید):

   > **توجه:** از [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) برای مدل‌های میزبانی‌شده استفاده کنید. [درس 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) به‌جای کلیدهای API مدل از Microsoft Entra ID استفاده می‌کند؛ راه‌اندازی مخصوص همان درس را دنبال کنید.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **فایل را ذخیره کنید**: تغییرات را ذخیره کنید و ویرایشگر متن را ببندید.

5. **نصب `python-dotenv`**: اگر قبلاً این کار را نکرده‌اید، باید `python-dotenv` بستهٔ `.env` را نصب کنید تا متغیرهای محیطی از فایل در برنامهٔ پایتون شما بارگذاری شوند. می‌توانید آن را با استفاده از `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **بارگذاری متغیرهای محیطی در اسکریپت پایتون**: در اسکریپت پایتونتان، از بستهٔ `python-dotenv` برای بارگذاری متغیرهای محیطی از فایل `.env` استفاده کنید:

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

همین بود! شما با موفقیت یک فایل `.env` ایجاد کرده‌اید، اطلاعات کاربری Microsoft Foundry Models خود را به آن افزوده‌اید و آن‌ها را در برنامهٔ پایتون خود بارگذاری کرده‌اید.

## نحوهٔ اجرای محلی روی رایانهٔ شما

برای اجرای نمونه‌های پایتون به‌صورت محلی، [Python 3.14.11 را نصب کنید](https://www.python.org/downloads/release/python-31411/) و از [راهنمای راه‌اندازی محلی](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)پیروی کنید. حداقل نسخهٔ پایتون برای این دوره 3.12 است. درس 17 وابستگی‌های مخصوص خود را دارد؛ گزینهٔ جایگزین .NET آن به SDK مربوط به .NET 8 یا جدیدتر نیاز دارد.

سپس برای استفاده از مخزن، باید آن را کلون کنید:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

پس از دریافت همهٔ فایل‌ها، می‌توانید شروع کنید!

## مراحل اختیاری

### نصب Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) یک نصب‌کنندهٔ کم‌حجم برای نصب [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)، پایتون و چند بسته است.
Conda خود یک مدیر بسته است که راه‌اندازی و جابه‌جایی میان محیط‌های مختلف پایتون [**مجازی**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) و بسته‌ها را آسان می‌کند. همچنین برای نصب بسته‌هایی که از طریق `pip`.

در دسترس نیستند، بسیار کاربردی است. می‌توانید از [راهنمای نصب MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) برای راه‌اندازی آن پیروی کنید.

پس از نصب Miniconda، باید مخزن [را کلون کنید](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (اگر قبلاً این کار را نکرده‌اید)

از فایل `.devcontainer/environment.yml` ارائه‌شده استفاده کنید. این فایل جدیدترین نسخهٔ پایتون
3.14 را که در کانال `defaults` در دسترس است انتخاب می‌کند:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

انتشارهای Conda ممکن است از Python.org عقب بمانند. برای استفاده از نسخهٔ دقیق Python 3.14.11،
گزینهٔ پایتون بومی را در [راهنمای راه‌اندازی محلی](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
دنبال کنید. برای درسی که فایل نیازمندی‌های مخصوص خود را دارد، محیطی جداگانه ایجاد کنید و
آن نیازمندی‌ها را نصب کنید، نه اینکه پشته‌های SDK را با هم ترکیب کنید.

پس از انجام این کار، می‌توانید با اجرای دستورهای زیر در خط فرمان، محیط Conda خود را ایجاد کنید/ترمینال

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

اگر با مشکلی روبه‌رو شدید، به [راهنمای محیط‌های Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) مراجعه کنید.

### استفاده از Visual Studio Code همراه با افزونهٔ پشتیبانی از Python

توصیه می‌کنیم برای این دوره از ویرایشگر [Visual Studio Code ((VS Code))](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) به‌همراه افزونهٔ [پشتیبانی از Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) استفاده کنید. البته این صرفاً یک توصیه است و الزام قطعی نیست

> **توجه**: با بازکردن مخزن دوره در VS Code، می‌توانید پروژه را درون یک کانتینر راه‌اندازی کنید. این امکان به‌دلیل وجود پوشهٔ [ویژهٔ `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) داخل مخزن دوره فراهم شده است. در ادامه بیشتر دربارهٔ آن توضیح می‌دهیم.

> **توجه**: پس از کلون‌کردن و بازکردن پوشه در VS Code، این برنامه به‌طور خودکار پیشنهاد می‌کند یک افزونهٔ پشتیبانی از Python نصب کنید.

> **توجه**: اگر VS Code پیشنهاد کرد مخزن را دوباره در کانتینر باز کنید، برای استفاده از نسخهٔ پایتون نصب‌شده به‌صورت محلی، این درخواست را رد کنید.

### استفاده از Jupyter در مرورگر

همچنین می‌توانید روی پروژه با استفاده از محیط [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) مستقیماً در مرورگرتان کار کنید. هر دو محیط Jupyter کلاسیک و [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) محیط توسعهٔ نسبتاً خوشایندی با قابلیت‌هایی مانند تکمیل خودکار، برجسته‌سازی کد و غیره فراهم می‌کنند.

برای اجرای Jupyter به‌صورت محلی، به ترمینال/خط فرمان بروید، به پوشهٔ دوره وارد شوید و دستور زیر را اجرا کنید:

```bash
jupyter notebook
```

یا

```bash
jupyterhub
```

این کار یک نمونهٔ Jupyter را اجرا می‌کند و نشانی URL دسترسی به آن در پنجرهٔ خط فرمان نمایش داده می‌شود.

پس از بازکردن نشانی URL، باید طرح کلی دوره را ببینید و بتوانید به هر `*.ipynb` فایلی بروید. برای مثال، `08-building-search-applications/python/oai-solution.ipynb`.

### اجرا در کانتینر

یکی از گزینه‌های جایگزین برای راه‌اندازی همه‌چیز روی رایانه یا Codespace، استفاده از یک [کانتینر](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)است. پوشهٔ ویژهٔ `.devcontainer` در مخزن دوره به VS Code امکان می‌دهد پروژه را درون یک کانتینر راه‌اندازی کند. خارج از Codespaces، این کار به نصب Docker نیاز دارد و راستش کمی دردسر دارد؛ بنابراین فقط به کسانی توصیه می‌کنیم که در کار با کانتینرها تجربه دارند.

یکی از بهترین راه‌ها برای امن نگه‌داشتن کلیدهای API هنگام استفاده از GitHub Codespaces، بهره‌گیری از Codespace Secrets است. برای کسب اطلاعات بیشتر، لطفاً از [راهنمای مدیریت secrets در Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) پیروی کنید.


## درس‌ها و الزامات فنی

این دوره شامل درس‌های «یادگیری» است که مفاهیم هوش مصنوعی مولد را توضیح می‌دهند و درس‌های «ساخت» که نمونه‌های کدنویسی عملی را در هر دو زبان **Python** و **TypeScript** در صورت امکان ارائه می‌کنند.

بسیاری از درس‌های برنامه‌نویسی از Azure OpenAI در Microsoft Foundry استفاده می‌کنند. به یک اشتراک Azure
، استقرار یک مدل واجد شرایط و روش احراز هویت پشتیبانی‌شده
توسط آن نمونه نیاز دارید. دسترسی به مدل، منطقه، سهمیه و چرخهٔ عمر متفاوت است. از
[راهنمای راه‌اندازی ارائه‌دهنده](./03-providers.md?WT.mc_id=academic-105485-koreyst) پیروی کنید و
فرض نکنید که هر منبعی اجازهٔ استفاده از کلیدهای API را می‌دهد یا می‌توان هر مدل کاتالوگ را مستقر کرد.

هر درس برنامه‌نویسی همچنین شامل یک فایل `README.md` است که می‌توانید کد و خروجی‌ها را بدون اجرای چیزی در آن ببینید.

## اولین استفاده از سرویس Azure OpenAI

اگر اولین بار است که با سرویس Azure OpenAI کار می‌کنید، لطفاً برای آشنایی با نحوهٔ [ایجاد و استقرار یک منبع Azure OpenAI Service، این راهنما را دنبال کنید.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## اولین استفاده از OpenAI API

اگر اولین بار است که با OpenAI API کار می‌کنید، لطفاً برای آشنایی با نحوهٔ [ایجاد و استفاده از Interface، این راهنما را دنبال کنید.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## آشنایی با دیگر فراگیران

ما کانال‌هایی در سرور رسمی [Discord انجمن هوش مصنوعی](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) خود ایجاد کرده‌ایم تا بتوانید با دیگر فراگیران آشنا شوید. این راهی عالی برای ارتباط با کارآفرینان، سازندگان، دانشجویان هم‌فکر و هر کسی است که می‌خواهد در حوزهٔ هوش مصنوعی مولد پیشرفت کند.

[![پیوستن به کانال Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

تیم پروژه نیز در این سرور Discord حضور خواهد داشت تا به فراگیران کمک کند.

## مشارکت

این دوره ابتکاری متن‌باز است. اگر موردی برای بهبود یا مشکلی مشاهده کردید، لطفاً یک [درخواست ادغام](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) ایجاد کنید یا یک [ایراد GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

ثبت کنید. تیم پروژه همهٔ مشارکت‌ها را پیگیری خواهد کرد. مشارکت در پروژه‌های متن‌باز راهی فوق‌العاده برای پیشرفت حرفه‌ای در هوش مصنوعی مولد است.

برای بیشتر مشارکت‌ها لازم است با یک توافق‌نامهٔ مجوز مشارکت‌کننده موافقت کنید ((CLA)) که در آن اعلام می‌کنید حق اعطای مجوز استفاده از مشارکتتان را دارید و واقعاً این حق را به ما اعطا می‌کنید. برای جزئیات، به [وب‌سایت CLA، توافق‌نامهٔ مجوز مشارکت‌کننده، مراجعه کنید](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

مهم: هنگام ترجمهٔ متن در این مخزن، لطفاً از ترجمهٔ ماشینی استفاده نکنید. ترجمه‌ها را از طریق انجمن بررسی خواهیم کرد؛ بنابراین فقط برای ترجمه به زبان‌هایی داوطلب شوید که به آن‌ها تسلط دارید.

هنگامی که درخواست ادغام ارسال می‌کنید، یک CLA-bot به‌طور خودکار تشخیص می‌دهد که آیا باید CLA ارائه دهید یا نه و درخواست ادغام را متناسب با آن علامت‌گذاری می‌کند (برای مثال، با برچسب یا نظر). کافی است دستورالعمل‌های ربات را دنبال کنید. این کار را فقط یک بار برای همهٔ مخازنی که از CLA ما استفاده می‌کنند انجام خواهید داد.

این پروژه از [آیین‌نامهٔ رفتاری متن‌باز مایکروسافت](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)پیروی می‌کند. برای اطلاعات بیشتر، پرسش‌های متداول آیین‌نامهٔ رفتاری را بخوانید یا با [نشانی ایمیل opencode](mailto:opencode@microsoft.com) برای هرگونه پرسش یا نظر دیگر تماس بگیرید.

## بیایید شروع کنیم

اکنون که مراحل لازم برای تکمیل این دوره را انجام داده‌اید، بیایید با دریافت یک [مقدمه‌ای درباره هوش مصنوعی مولد و مدل‌های زبانی بزرگ](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->