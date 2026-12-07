# انتخاب و پیکربندی ارائه‌دهنده LLM 🔑

تمرین‌ها **ممکن است** برای کار با یک یا چند استقرار مدل زبانی بزرگ (LLM) از طریق ارائه‌دهنده خدمات پشتیبانی‌شده‌ای مانند OpenAI، Azure یا Hugging Face نیز تنظیم شوند. این ارائه‌دهندگان یک _نقطه پایانی میزبانی‌شده_ (API) فراهم می‌کنند که با اطلاعات احراز هویت مناسب (کلید API یا توکن)می‌توانیم به‌صورت برنامه‌نویسی به آن دسترسی داشته باشیم. در این دوره، این ارائه‌دهندگان را بررسی می‌کنیم:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) با مدل‌های متنوع، از جمله سری اصلی GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) برای مدل‌های OpenAI با تمرکز بر آمادگی سازمانی
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) برای مدل‌های OpenAI، Meta، Mistral، Cohere، Microsoft و دیگران، با احراز هویت Microsoft Entra ID یا کلید API منبع، بسته به پشتیبانی نقطه پایانی
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) برای مدل‌های متن‌باز و سرور استنتاج
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) یا [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) اگر ترجیح می‌دهید مدل‌ها را کاملاً آفلاین روی دستگاه خود اجرا کنید، بدون نیاز به اشتراک ابری

**برای این تمرین‌ها باید از حساب‌های خودتان استفاده کنید**. تمرین‌ها اختیاری هستند، بنابراین می‌توانید بسته به علاقه خود یک، همه یا هیچ‌کدام از ارائه‌دهندگان را تنظیم کنید. راهنمایی‌هایی برای ثبت‌نام:

| ثبت‌نام | هزینه | کلید API | محیط آزمایشی | توضیحات |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [قیمت‌گذاری](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [مبتنی بر پروژه](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [بدون کدنویسی، وب](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | چندین مدل موجود است |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [قیمت‌گذاری](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [شروع سریع SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [شروع سریع Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [برای دسترسی باید از پیش درخواست دهید](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [قیمت‌گذاری](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [راه‌اندازی پروژه](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [محیط آزمایشی Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | اشتراک Azure لازم است؛ هزینه‌های مدل/ابزار، شرایط استفاده آزمایشی و سهمیه‌ها را بررسی کنید |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [قیمت‌گذاری](https://huggingface.co/pricing) | [توکن‌های دسترسی](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat مدل‌های محدودی دارد](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | رایگان (روی دستگاه شما اجرا می‌شود) | لازم نیست | [CLI محلی/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | کاملاً آفلاین، نقطه پایانی سازگار با OpenAI |
| | | | | |

دستورالعمل‌های زیر را برای _پیکربندی_ این مخزن جهت استفاده با ارائه‌دهندگان مختلف دنبال کنید. تمرین‌هایی که به ارائه‌دهنده خاصی نیاز دارند، یکی از این برچسب‌ها را در نام فایل خود دارند:

- `aoai` - نیازمند نقطه پایانی و کلید Azure OpenAI
- `oai` - نیازمند نقطه پایانی و کلید OpenAI
- `hf` - نیازمند توکن Hugging Face
- `githubmodels` - پیشوند قدیمی نام فایل؛ این نمونه‌های منتقل‌شده به نقطه پایانی و کلید Microsoft Foundry Models نیاز دارند

می‌توانید یک، هیچ‌کدام یا همه ارائه‌دهندگان را پیکربندی کنید. تمرین‌های مربوطه در صورت نبود اطلاعات احراز هویت خطا می‌دهند.

## ایجاد فایل `.env` برای پیکربندی

فرض می‌کنیم راهنمای بالا را خوانده‌اید، نزد ارائه‌دهنده مربوطه ثبت‌نام کرده‌اید و اطلاعات احراز هویت لازم را دریافت کرده‌اید (API_KEY یا توکن). در مورد Azure OpenAI، فرض می‌کنیم یک استقرار معتبر از سرویس Azure OpenAI نیز دارید (نقطه پایانی) که حداقل یک مدل GPT برای تکمیل چت در آن مستقر شده است.

گام بعدی پیکربندی **متغیرهای محیطی محلی** به شکل زیر است:

1. در پوشه ریشه به دنبال فایل `.env.copy` بگردید که باید محتوایی شبیه به این داشته باشد:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. با دستور زیر آن فایل را در `.env` کپی کنید. این فایل _در gitignore قرار دارد_, تا اطلاعات محرمانه محفوظ بمانند.

   ```bash
   cp .env.copy .env
   ```

3. مقادیر را وارد کنید (جای‌نگهدارهای سمت راست `=`) را همان‌طور که در بخش بعدی توضیح داده شده است، جایگزین کنید.

4. (اختیاری) اگر از GitHub Codespaces استفاده می‌کنید، می‌توانید متغیرهای محیطی را به‌صورت _اسرار Codespaces_ مرتبط با این مخزن ذخیره کنید. در این صورت، نیازی به تنظیم فایل محلی .env نخواهید داشت. **با این حال، توجه داشته باشید که این گزینه فقط در صورت استفاده از GitHub Codespaces کار می‌کند.** اگر به‌جای آن از Docker Desktop استفاده می‌کنید، همچنان باید فایل .env را تنظیم کنید.

## تکمیل فایل `.env` با مقادیر

بیایید نگاهی سریع به نام متغیرها بیندازیم تا بدانیم هرکدام نشان‌دهنده چیست:

| متغیر  | توضیحات  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | این توکن دسترسی کاربری است که در پروفایل خود تنظیم کرده‌اید |
| OPENAI_API_KEY | این کلید مجوز استفاده از سرویس برای نقاط پایانی OpenAI غیر از Azure است |
| AZURE_OPENAI_API_KEY | این کلید مجوز استفاده از آن سرویس است |
| AZURE_OPENAI_ENDPOINT | این نقطه پایانی مستقرشده برای یک منبع Azure OpenAI است |
| AZURE_OPENAI_DEPLOYMENT | این نقطه پایانی استقرار مدل _تولید متن_ است |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | این نقطه پایانی استقرار مدل _تعبیه‌سازی متن_ است |
| AZURE_INFERENCE_ENDPOINT | این نقطه پایانی پایه منبع Microsoft Foundry شماست (برای مثال `https://<resource-name>.services.ai.azure.com`)، که برای Microsoft Foundry Models استفاده می‌شود. نمونه‌ها `/openai/v1/` را به آن اضافه می‌کنند |
| AZURE_INFERENCE_CREDENTIAL | این کلید API پروژه Microsoft Foundry شماست |
| | |

توجه: دو متغیر آخر Azure OpenAI به‌ترتیب نشان‌دهنده مدل پیش‌فرض برای تکمیل چت (تولید متن) و جست‌وجوی برداری (تعبیه‌سازی) هستند. دستورالعمل تنظیم آن‌ها در تمرین‌های مربوطه ارائه می‌شود.

## پیکربندی Azure OpenAI: از طریق پورتال

> **توجه:** سرویس Azure OpenAI اکنون بخشی از [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)است. منابع و استقرارها همچنان در Azure Portal نمایش داده می‌شوند، اما مدیریت روزمره مدل‌ها (استقرارها، محیط آزمایشی، پایش) اکنون به‌جای «Azure OpenAI Studio» مستقل قدیمی، در پورتال Foundry انجام می‌شود.

مقادیر نقطه پایانی و کلید Azure OpenAI در [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) یافت می‌شوند، پس از آنجا شروع می‌کنیم.

1. به [Azure Portal بروید](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. روی گزینه **Keys and Endpoint** در نوار کناری (منوی سمت چپ).
1. کلیک کنید. روی **Show Keys** کلیک کنید؛ باید این موارد را ببینید: KEY 1، KEY 2 و Endpoint.
1. از مقدار KEY 1 استفاده کنید برای AZURE_OPENAI_API_KEY
1. از مقدار Endpoint استفاده کنید برای AZURE_OPENAI_ENDPOINT

سپس به نقاط پایانی مدل‌های خاصی که مستقر کرده‌ایم نیاز داریم.

1. روی گزینه **Model deployments** در نوار کناری (منوی سمت چپ) منبع Azure OpenAI کلیک کنید.
1. در صفحه مقصد، کلیک کنید روی **Go to Microsoft Foundry portal** (یا **Manage Deployments**, بسته به نوع منبع شما)

این کار شما را به پورتال Microsoft Foundry می‌برد، جایی که مقادیر دیگر را طبق توضیحات زیر پیدا می‌کنیم.

## پیکربندی Azure OpenAI: از طریق پورتال Microsoft Foundry

1. به [پورتال Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **از طریق منبع خود** همان‌طور که در بالا توضیح داده شد بروید.
1. روی زبانه **Deployments** کلیک کنید (نوار کناری سمت چپ) تا مدل‌های مستقرشده فعلی را ببینید.
1. اگر مدل موردنظر شما مستقر نشده است، از **Deploy model** برای استقرار آن از [فهرست مدل‌ها استفاده کنید](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. به یک مدل _تولید متن_ نیاز دارید؛ پیشنهاد ما: **gpt-5-mini**
1. به یک مدل _تعبیه‌سازی متن_ نیاز دارید؛ پیشنهاد ما **text-embedding-3-small**

اکنون متغیرهای محیطی را با _نام استقرار_ استفاده‌شده به‌روزرسانی کنید. این نام معمولاً با نام مدل یکسان است، مگر اینکه صراحتاً آن را تغییر داده باشید. برای مثال، ممکن است داشته باشید:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**فراموش نکنید پس از اتمام کار فایل .env را ذخیره کنید**. اکنون می‌توانید از فایل خارج شوید و به دستورالعمل‌های اجرای نوت‌بوک بازگردید.

## پیکربندی OpenAI: از طریق پروفایل

کلید API مربوط به OpenAI را می‌توانید در [حساب OpenAI خود](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)پیدا کنید. اگر حساب ندارید، می‌توانید ثبت‌نام کرده و یک کلید API بسازید. پس از دریافت کلید، می‌توانید از آن برای تکمیل `OPENAI_API_KEY` متغیر موجود در `.env` فایل استفاده کنید.

## پیکربندی Hugging Face: از طریق پروفایل

توکن Hugging Face را می‌توانید در پروفایل خود در بخش [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)پیدا کنید. آن را به‌صورت عمومی منتشر یا به اشتراک نگذارید. در عوض، برای استفاده در این پروژه توکن جدیدی بسازید و آن را در `.env` فایل، در متغیر `HUGGING_FACE_API_KEY` کپی کنید. _توجه::_ این مورد از نظر فنی کلید API نیست، اما برای احراز هویت استفاده می‌شود، بنابراین برای حفظ یکپارچگی همین نام‌گذاری را نگه می‌داریم.

## پیکربندی Microsoft Foundry Models: از طریق پورتال

> **توجه:** Microsoft Foundry Models فهرستی از مدل‌های چندین ارائه‌دهنده ارائه می‌دهد. استفاده از آن لزوماً رایگان نیست: صورت‌حساب اشتراک، قیمت مدل‌ها و سهمیه‌ها را بررسی کنید. نمونه‌های فعلی دوره از SDK استاندارد OpenAI از طریق نقطه پایانی `/openai/v1/` منبع استفاده می‌کنند.

1. به [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) بروید و یک پروژه Foundry ایجاد کنید (یا باز کنید) وارد آن شوید.
1. در [فهرست مدل‌ها](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) بگردید و مدلی را مستقر کنید، برای مثال `gpt-5-mini`.
1. در صفحه **Overview** پروژه، **نقطه پایانی** و **کلید API را کپی کنید**.
1. از مقدار کلید برای `AZURE_INFERENCE_CREDENTIAL` و از نشانی پایه منبع برای `AZURE_INFERENCE_ENDPOINT` در `.env` فایل خود استفاده کنید؛ فقط `https://<resource-name>.services.ai.azure.com`، بدون پسوند `/models` یا `/api/projects/...` را وارد کنید. نمونه‌ها `/openai/v1/` را به آن اضافه می‌کنند و از SDK `openai` استفاده می‌کنند، بنابراین همان نقطه پایانی برای مدل‌های OpenAI (برای مثال `gpt-5-mini`) و سایر مدل‌های فهرست (برای مثال `Llama-3.3-70B-Instruct`).

### درس ۱۷: راه‌اندازی عامل بدون کلید

[درس ۱۷](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) از **نقطه پایانی
پروژه**, استفاده می‌کند، نه نشانی پایه منبع در بالا. این درس به Python 3.11+ (یا SDK مربوط به .NET 8
نیاز دارد)، همچنین به یک مدل مستقرشده و یک هویت Entra دارای نقش **Foundry User** نیاز دارد
(که قبلاً **Azure AI User**) نام داشت، در
محدوده مناسب. ایجاد منبع/استقرار به مجوزهای بیشتری نیاز دارد.
راهنمای [شروع سریع منبع Foundry را دنبال کنید](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

اجرا کنید `az login`، اشتراک خود را انتخاب کنید، سپس
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) درس ۱۷ را در `.env` در فهرست همان درس کپی کنید:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

به‌جای افزودن Agent Framework به محیط
سراسری دوره، وابستگی‌های نسخه‌ثابت درس را نصب کنید. نمونه‌ها از `AzureCliCredential` در Python و
`DefaultAzureCredential` در .NET استفاده می‌کنند. برای برنامه‌های مستقرشده، هویت مدیریت‌شده را
به‌صراحت پیکربندی کنید. به کلید API مدل یا اطلاعات احراز هویت GitHub نیازی نیست.

## آفلاین / ارائه‌دهندگان محلی

اگر ترجیح می‌دهید به‌هیچ‌وجه از اشتراک ابری استفاده نکنید، می‌توانید مدل‌های باز سازگار را مستقیماً روی دستگاه خود اجرا کنید:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - محیط اجرای مایکروسافت روی دستگاه. بهترین ارائه‌دهنده اجرا را به‌طور خودکار انتخاب می‌کند (NPU، GPU یا CPU) و یک نقطه پایانی سازگار با OpenAI ارائه می‌دهد، بنابراین می‌توانید بیشتر کدهای نمونه این دوره را با کمترین تغییر دوباره استفاده کنید. برای شروع، [مستندات Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) را ببینید یا با دستور زیر نصب کنید `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - جایگزینی محبوب برای اجرای محلی مدل‌های باز مانند Llama، Phi، Mistral و Gemma.

برای نمونه‌های عملی استفاده از هر دو گزینه، [درس ۱۹: ساخت با SLMها](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) را ببینید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->