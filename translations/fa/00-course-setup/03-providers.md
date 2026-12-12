# انتخاب و پیکربندی ارائه‌دهندهٔ LLM 🔑

تکالیف **ممکن است** همچنین طوری پیکربندی شوند که با یک یا چند مدل زبانی بزرگ (LLM) از طریق ارائه‌دهندهٔ سرویس پشتیبانی‌شده‌ای مانند OpenAI، Azure یا Hugging Face کار کنند. این‌ها یک _نقطهٔ پایانی میزبانی‌شده_ (API) فراهم می‌کنند که با اعتبارنامه‌های مناسب می‌توانیم به‌صورت برنامه‌نویسی‌شده به آن دسترسی داشته باشیم (کلید API یا توکن). در این دوره، این ارائه‌دهندگان را بررسی می‌کنیم:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) با مدل‌های متنوع، از جمله سری اصلی GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) برای مدل‌های OpenAI با تمرکز بر آمادگی سازمانی
 - [مدل‌های Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) برای مدل‌های OpenAI، Meta، Mistral، Cohere، Microsoft و موارد دیگر؛ با احراز هویت از طریق Microsoft Entra ID یا کلید API منبع، در صورت پشتیبانی نقطهٔ پایانی
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) برای مدل‌های متن‌باز و سرور استنتاج
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) یا [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) اگر ترجیح می‌دهید مدل‌ها را کاملاً آفلاین و روی دستگاه خود اجرا کنید، بدون نیاز به اشتراک ابری

**برای این تمرین‌ها باید از حساب‌های خودتان استفاده کنید**. انجام تکالیف اختیاری است؛ بنابراین می‌توانید با توجه به علاقه‌تان یک، همه یا هیچ‌یک از ارائه‌دهندگان را پیکربندی کنید. چند راهنمایی برای ثبت‌نام:

| ثبت‌نام | هزینه | کلید API | محیط آزمایشی | توضیحات |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [قیمت‌گذاری](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [مبتنی بر پروژه](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [بدون کدنویسی، وب](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | چندین مدل در دسترس است |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [قیمت‌گذاری](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [راهنمای سریع SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [راهنمای سریع Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [باید از پیش برای دسترسی درخواست دهید](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [قیمت‌گذاری](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [راه‌اندازی پروژه](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [محیط آزمایشی Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | به اشتراک Azure نیاز است؛ هزینه‌های/ابزارهای مدل، واجد شرایط بودن دورهٔ آزمایشی و سهمیه‌ها را بررسی کنید |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [قیمت‌گذاری](https://huggingface.co/pricing) | [توکن‌های دسترسی](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [مدل‌های Hugging Chat محدود هستند](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | رایگان (روی دستگاه شما اجرا می‌شود) | نیازی نیست | [رابط خط فرمان محلی/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | کاملاً آفلاین، نقطهٔ پایانی سازگار با OpenAI |
| | | | | |

دستورالعمل‌های زیر را دنبال کنید تا _پیکربندی کنید_ این مخزن را برای استفاده از ارائه‌دهندگان مختلف. نام فایل تکالیفی که به ارائه‌دهندهٔ مشخصی نیاز دارند، یکی از این برچسب‌ها را دارد:

- `aoai` - به نقطهٔ پایانی و کلید Azure OpenAI نیاز دارد
- `oai` - به نقطهٔ پایانی و کلید OpenAI نیاز دارد
- `hf` - به توکن Hugging Face نیاز دارد
- `githubmodels` - پیشوند نام فایل قدیمی؛ این نمونه‌های منتقل‌شده به نقطهٔ پایانی و کلید Microsoft Foundry Models نیاز دارند

می‌توانید یک، هیچ‌کدام یا همهٔ ارائه‌دهندگان را پیکربندی کنید. تکالیف مرتبط در صورت نبود اعتبارنامه‌ها صرفاً با خطا مواجه می‌شوند.

## ایجاد فایل `.env` فایل

فرض می‌کنیم راهنمایی‌های بالا را خوانده‌اید، در ارائه‌دهندهٔ مربوطه ثبت‌نام کرده‌اید و اعتبارنامه‌های احراز هویت لازم را دریافت کرده‌اید (API_KEY یا توکن). در مورد Azure OpenAI، فرض می‌کنیم یک استقرار معتبر از Azure OpenAI Service نیز دارید (نقطهٔ پایانی) که دست‌کم یک مدل GPT برای تکمیل گفتگو در آن مستقر شده است.

گام بعدی، پیکربندی **متغیرهای محیط محلی** به این صورت است:

1. در پوشهٔ ریشه، فایل `.env.copy` را پیدا کنید که محتوایی مانند این داشته باشد:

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

2. آن فایل را با دستور زیر در `.env` کپی کنید. این فایل _در gitignore قرار گرفته است_, تا از اسرار محافظت شود.

   ```bash
   cp .env.copy .env
   ```

3. مقادیر را وارد کنید (جای‌نگهدارهای سمت راستِ `=`) را مطابق توضیحات بخش بعد جایگزین کنید.

4. (گزینه) اگر از GitHub Codespaces استفاده می‌کنید، می‌توانید متغیرهای محیطی را به‌عنوان _اسرار Codespaces_ مرتبط با این مخزن ذخیره کنید. در این صورت، نیازی به راه‌اندازی فایل .env محلی ندارید. **بااین‌حال، توجه کنید که این گزینه فقط در صورت استفاده از GitHub Codespaces کار می‌کند.** اگر به‌جای آن از Docker Desktop استفاده می‌کنید، همچنان باید فایل .env را راه‌اندازی کنید.

## مقداردهی فایل `.env` فایل

بیایید نگاهی سریع به نام متغیرها بیندازیم تا بفهمیم نشان‌دهندهٔ چه چیزی هستند:

| متغیر  | توضیحات  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | این همان توکن دسترسی کاربری است که در نمایهٔ خود تنظیم کرده‌اید |
| OPENAI_API_KEY | این کلید احراز هویت برای استفاده از سرویس در نقاط پایانی غیر Azure OpenAI است |
| AZURE_OPENAI_API_KEY | این کلید احراز هویت برای استفاده از آن سرویس است |
| AZURE_OPENAI_ENDPOINT | این نقطهٔ پایانی مستقرشده برای یک منبع Azure OpenAI است |
| AZURE_OPENAI_DEPLOYMENT | این نقطهٔ پایانی استقرار مدل _تولید متن_ است |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | این نقطهٔ پایانی استقرار مدل _بردارسازی متن_ است |
| AZURE_INFERENCE_ENDPOINT | این نشانی پایهٔ نقطهٔ پایانی منبع Microsoft Foundry شماست (برای مثال `https://<resource-name>.services.ai.azure.com`)، که برای Microsoft Foundry Models استفاده می‌شود. نمونه‌ها به انتهای آن اضافه می‌کنند `/openai/v1/` به آن |
| AZURE_INFERENCE_CREDENTIAL | این کلید API پروژهٔ Microsoft Foundry شماست |
| | |

توجه: دو متغیر آخر Azure OpenAI به مدل پیش‌فرض برای تکمیل گفتگو (تولید متن) و جست‌وجوی برداری (بردارسازی) به‌ترتیب اشاره دارند. دستورالعمل‌های تنظیم آن‌ها در تکالیف مربوطه ارائه می‌شوند.

## پیکربندی Azure OpenAI: از پورتال

> **توجه:** Azure OpenAI Service اکنون بخشی از [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)است. منابع و استقرارها همچنان در Azure Portal نمایش داده می‌شوند، اما مدیریت روزمرهٔ مدل‌ها، (استقرارها، محیط آزمایشی و پایش) اکنون به‌جای «Azure OpenAI Studio» مستقلِ قدیمی، در پورتال Foundry انجام می‌شود.

مقادیر نقطهٔ پایانی و کلید Azure OpenAI را می‌توانید در [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) پیدا کنید؛ پس از همان‌جا شروع می‌کنیم.

1. به [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. بروید و **Keys and Endpoint** را در نوار کناری انتخاب کنید (منوی سمت چپ).
1. روی **Show Keys** کلیک کنید؛ باید موارد زیر را ببینید: KEY 1، KEY 2 و Endpoint.
1. از مقدار KEY 1 برای AZURE_OPENAI_API_KEY
1. و از مقدار Endpoint برای AZURE_OPENAI_ENDPOINT

استفاده کنید. سپس باید نقطه‌های پایانی مدل‌های مشخصی را که مستقر کرده‌ایم پیدا کنیم.

1. روی **Model deployments** در نوار کناری کلیک کنید (منوی سمت چپ) برای منبع Azure OpenAI.
1. در صفحهٔ مقصد، روی **Go to Microsoft Foundry portal** (یا **Manage Deployments**, کلیک کنید؛ بسته به نوع منبع شما)

به پورتال Microsoft Foundry منتقل می‌شوید؛ مقادیر دیگر را طبق توضیحات زیر آنجا پیدا می‌کنیم.

## پیکربندی Azure OpenAI: از پورتال Microsoft Foundry

1. به [پورتال Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **از منبع خود بروید** طبق توضیحات بالا.
1. روی زبانهٔ **Deployments** کلیک کنید (نوار کناری، سمت چپ) تا مدل‌های مستقرشدهٔ فعلی را ببینید.
1. اگر مدل موردنظرتان مستقر نشده است، از **Deploy model** برای استقرار آن از [فهرست مدل‌ها](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. استفاده کنید. به یک مدل _تولید متن_ نیاز دارید؛ این مدل را پیشنهاد می‌کنیم: **gpt-5-mini**
1. به یک مدل _بردارسازی متن_ نیاز دارید؛ این مدل را پیشنهاد می‌کنیم: **text-embedding-3-small**

اکنون متغیرهای محیطی را به‌روزرسانی کنید تا نام _استقرار_ استفاده‌شده را نشان دهند. معمولاً این نام با نام مدل یکسان است، مگر اینکه آن را صریحاً تغییر داده باشید. برای نمونه، ممکن است چنین مقادیری داشته باشید:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**یادتان نرود پس از پایان کار، فایل .env را ذخیره کنید**. اکنون می‌توانید از فایل خارج شوید و به دستورالعمل‌های اجرای نوت‌بوک برگردید.

## پیکربندی OpenAI: از نمایه

کلید API مربوط به OpenAI را می‌توانید در [حساب OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)خود پیدا کنید. اگر حساب ندارید، می‌توانید ثبت‌نام کنید و یک کلید API بسازید. پس از دریافت کلید، می‌توانید از آن برای مقداردهی متغیر `OPENAI_API_KEY` در `.env` فایل استفاده کنید.

## پیکربندی Hugging Face: از نمایه

توکن Hugging Face را می‌توانید در نمایهٔ خود، زیر بخش [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)پیدا کنید. این توکن‌ها را به‌صورت عمومی منتشر نکنید یا به اشتراک نگذارید. در عوض، برای استفاده در این پروژه یک توکن جدید بسازید و آن را در `.env` فایل، زیر متغیر `HUGGING_FACE_API_KEY` قرار دهید. _توجه:_ از نظر فنی، این یک کلید API نیست، اما برای احراز هویت استفاده می‌شود؛ بنابراین برای یکدستی، همان قرارداد نام‌گذاری را حفظ می‌کنیم.

## پیکربندی Microsoft Foundry Models: از پورتال

> **توجه:** Microsoft Foundry Models کاتالوگی از مدل‌های چندارائه‌دهنده‌ای ارائه می‌دهد. استفاده از آن لزوماً رایگان نیست: صورت‌حساب اشتراک، قیمت‌گذاری مدل و سهمیه‌ها را بررسی کنید. نمونه‌های فعلی دوره از SDK استاندارد OpenAI از طریق `/openai/v1/` نقطهٔ پایانی یک منبع استفاده می‌کنند.

1. به [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) بروید و (یک پروژهٔ Foundry ایجاد کنید) یا پروژه‌ای را باز کنید.
1. در [کاتالوگ مدل‌ها](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) بگردید و مدلی را مستقر کنید؛ برای مثال، `gpt-5-mini`.
1. در صفحهٔ **Overview** پروژه، **نقطهٔ پایانی** و **کلید API**.
1. را کپی کنید. از مقدار کلید برای `AZURE_INFERENCE_CREDENTIAL` و از نشانی پایهٔ منبع برای `AZURE_INFERENCE_ENDPOINT` در `.env` فایل استفاده کنید؛ فقط `https://<resource-name>.services.ai.azure.com`، بدون هیچ `/models` یا `/api/projects/...` پسوندی. نمونه‌ها آن را به انتها اضافه می‌کنند `/openai/v1/` و از `openai` SDK استفاده می‌کنند؛ بنابراین همان نقطهٔ پایانی برای مدل‌های OpenAI (مثلاً `gpt-5-mini`) و دیگر مدل‌های کاتالوگ (مثلاً `Llama-3.3-70B-Instruct`).

### درس ۱۷: راه‌اندازی عامل بدون کلید

[درس ۱۷](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) از **نقطهٔ پایانی پروژه
استفاده می‌کند،**, نه از نشانی پایهٔ منبعِ بالا. این درس به Python 3.12+ (یا .NET 8
SDK)، یک استقرار مدل و یک هویت Entra با نقش **Foundry User** نیاز دارد
(که پیش‌تر **Azure AI User**) نام داشت، در
دامنهٔ مناسب. ایجاد استقرار منبع/به مجوزهای بیشتری نیاز دارد.
راهنمای شروع سریع منبع [Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

را اجرا کنید، اشتراک خود را انتخاب کنید و سپس مقدار `az login`درس ۱۷ را کپی کنید
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) و در `.env` پوشهٔ همان درس قرار دهید:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

به‌جای افزودن Agent Framework به محیط کلی دوره، نیازمندی‌های تثبیت‌شدهٔ همان درس را نصب کنید.
نمونه‌ها از `AzureCliCredential` در Python و
`DefaultAzureCredential` در .NET استفاده می‌کنند. برای برنامه‌های مستقرشده، هویت مدیریت‌شده را صریحاً پیکربندی کنید. نیازی به کلید API مدل یا اعتبارنامهٔ GitHub نیست.
به‌صراحت پیکربندی کنید. نیازی به کلید API مدل یا اعتبارنامهٔ GitHub نیست.

## آفلاین / ارائه‌دهندگان محلی

اگر ترجیح می‌دهید اصلاً از اشتراک ابری استفاده نکنید، می‌توانید مدل‌های بازِ سازگار را مستقیماً روی دستگاه خود اجرا کنید:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - محیط اجرای روی‌دستگاهی Microsoft. این ابزار به‌طور خودکار بهترین ارائه‌دهندهٔ اجرا را انتخاب می‌کند (NPU، GPU یا CPU) و یک نقطهٔ پایانی سازگار با OpenAI ارائه می‌دهد؛ بنابراین می‌توانید بیشتر کدهای نمونهٔ این دوره را با کمترین تغییر دوباره استفاده کنید. برای شروع، به [مستندات Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) مراجعه کنید یا با این روش نصب کنید: `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - جایگزینی پرطرفدار برای اجرای محلی مدل‌های باز مانند Llama، Phi، Mistral و Gemma.

به [درس ۱۹: ساخت با SLMها](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) مراجعه کنید تا با هر دو گزینه تمرین‌های عملی انجام دهید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->