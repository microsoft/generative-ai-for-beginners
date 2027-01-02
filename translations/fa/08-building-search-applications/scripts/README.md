# آماده‌سازی داده‌های رونویسی

اسکریپت‌های آماده‌سازی داده‌های رونویسی، رونوشت ویدیوهای YouTube را دانلود می‌کنند و آن‌ها را برای استفاده در نمونهٔ Semantic Search with OpenAI Embeddings and Functions آماده می‌سازند.

اسکریپت‌های آماده‌سازی داده‌های رونویسی روی جدیدترین نسخه‌های Windows 11، macOS Ventura و Ubuntu 22.04 آزمایش شده‌اند (و نسخه‌های جدیدتر).

## ایجاد منابع موردنیاز Azure OpenAI Service

> [!IMPORTANT]
> پیشنهاد می‌کنیم Azure CLI را به جدیدترین نسخه به‌روزرسانی کنید تا از سازگاری با OpenAI مطمئن شوید
> به اینجا مراجعه کنید: [مستندات](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. یک گروه منابع ایجاد کنید

> [!NOTE]
> در این دستورالعمل‌ها از گروه منابعی با نام «semantic-video-search» در East US استفاده می‌کنیم.
> می‌توانید نام گروه منابع را تغییر دهید؛ اما اگر مکان منابع را تغییر می‌دهید، 
> جدول [دسترس‌پذیری مدل‌ها را بررسی کنید](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. یک منبع Azure OpenAI Service ایجاد کنید.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. نقطهٔ پایانی و کلیدها را برای استفاده در این برنامه دریافت کنید

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. مدل‌های زیر را مستقر کنید:
   - `text-embedding-3-small` نسخه `1`، با نام `text-embedding-3-small`
   - `gpt-6-luna` نسخه `2026-09-22`، با نام `gpt-6-luna`؛ ابتدا [بررسی چرخهٔ عمر ارائه‌دهنده](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) و دسترس‌پذیری منطقه‌ای را بررسی کنید

```console
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --scale-settings-scale-type "Standard"
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name gpt-6-luna \
    --model-name gpt-6-luna \
    --model-version "2026-09-22" \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "GlobalStandard"
```

## نرم‌افزارهای موردنیاز

- [Python 3.12 یا جدیدتر](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst)؛ برای محیطی تازه، Python 3.14.11 پیشنهاد می‌شود.

## متغیرهای محیطی

برای اجرای اسکریپت‌های آماده‌سازی داده‌های رونویسی YouTube، متغیرهای محیطی زیر لازم هستند.

### در Windows

پیشنهاد می‌کنیم متغیرها را به `user` متغیرهای محیطی خود اضافه کنید.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` برای [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### در Linux و macOS

پیشنهاد می‌کنیم دستورهای export زیر را به `~/.bashrc` یا `~/.zshrc` فایل اضافه کنید.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## کتابخانه‌های موردنیاز Python را نصب کنید

اسکریپت‌های آماده‌سازی داده‌ها در این مخزن قرار دارند؛ نیازی نیست مخزن نمونهٔ جداگانه‌ای را clone کنید. از ریشهٔ مخزن، وارد پوشهٔ scripts شوید و یک محیط مجازی ایجاد کنید.

در Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

در macOS و Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## اسکریپت‌های آماده‌سازی داده‌های رونویسی YouTube را اجرا کنید

دستور مربوط به سیستم‌عامل خود را از پوشهٔ `08-building-search-applications/scripts` اجرا کنید. اسکریپت‌ها از YouTube Data API و Azure OpenAI استفاده می‌کنند و ممکن است هزینه‌هایی در پی داشته باشند.

### در Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### در macOS و Linux

```bash
./prepare_transcripts_ai_show.sh
```

نمایهٔ جست‌وجوی سه‌دقیقه‌ای در `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->