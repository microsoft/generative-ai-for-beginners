# آماده‌سازی داده‌های رونویسی

اسکریپت‌های آماده‌سازی داده‌های رونویسی، رونوشت‌های ویدئوهای YouTube را دانلود می‌کنند و برای استفاده در نمونهٔ جست‌وجوی معنایی با تعبیه‌ها و توابع OpenAI آماده می‌کنند.

اسکریپت‌های آماده‌سازی داده‌های رونویسی روی آخرین نسخه‌های Windows 11، macOS Ventura و Ubuntu 22.04 (و بالاتر) آزمایش شده‌اند.

## ایجاد منابع موردنیاز Azure OpenAI Service

> [!IMPORTANT]
> پیشنهاد می‌کنیم Azure CLI را به آخرین نسخه به‌روزرسانی کنید تا از سازگاری با OpenAI اطمینان حاصل شود
> [مستندات](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst) را ببینید

1. ایجاد یک گروه منابع

> [!NOTE]
> در این دستورالعمل‌ها از گروه منابعی با نام "semantic-video-search" در East US استفاده می‌کنیم.
> می‌توانید نام گروه منابع را تغییر دهید، اما هنگام تغییر مکان منابع،
> [جدول دسترس‌پذیری مدل‌ها](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst) را بررسی کنید.

```console
az group create --name semantic-video-search --location eastus
```

1. ایجاد یک منبع Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. دریافت نقطهٔ پایانی و کلیدها برای استفاده در این برنامه

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. استقرار مدل‌های زیر:
   - `text-embedding-3-small` نسخهٔ `1`، با نام `text-embedding-3-small`
   - `gpt-5-mini` با نام `gpt-5-mini`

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
    --deployment-name gpt-5-mini \
    --model-name gpt-5-mini \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "Standard"
```

## نرم‌افزارهای موردنیاز

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) یا جدیدتر

## متغیرهای محیطی

برای اجرای اسکریپت‌های آماده‌سازی داده‌های رونویسی YouTube، متغیرهای محیطی زیر لازم هستند.

### در Windows

توصیه می‌شود متغیرها را به متغیرهای محیطی `user` اضافه کنید.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` برای [USER] > `New`.

```text
AZURE_OPENAI_API_KEY  \<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT \<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME \<your Azure OpenAI Service model deployment name>
GOOGLE_DEVELOPER_API_KEY = \<your Google developer API key>
```

<!-- You can add the environment variables to your PowerShell profile.

```powershell
$env:AZURE_OPENAI_API_KEY = "<your Azure OpenAI Service API key>"
$env:AZURE_OPENAI_ENDPOINT = "<your Azure OpenAI Service endpoint>"
$env:AZURE_OPENAI_MODEL_DEPLOYMENT_NAME = "<your Azure OpenAI Service model deployment name>"
$env:GOOGLE_DEVELOPER_API_KEY = "<your Google developer API key>"
``` -->

### در Linux و macOS

توصیه می‌شود دستورهای export زیر را به فایل `~/.bashrc` یا `~/.zshrc` خود اضافه کنید.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## نصب کتابخانه‌های Python موردنیاز

1. اگر [کلاینت git](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) از قبل نصب نشده است، آن را نصب کنید.
1. از پنجرهٔ `Terminal`، نمونه را در پوشهٔ مخزن دلخواه خود شبیه‌سازی کنید.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. به پوشهٔ `data_prep` بروید.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. یک محیط مجازی Python ایجاد کنید.

    در Windows:

    ```powershell
    python -m venv .venv
    ```

    در macOS و Linux:

    ```bash
    python3 -m venv .venv
    ```

1. محیط مجازی Python را فعال کنید.

   در Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   در macOS و Linux:

   ```bash
   source .venv/bin/activate
   ```

1. کتابخانه‌های موردنیاز را نصب کنید.

   در Windows:

   ```powershell
   pip install -r requirements.txt
   ```

   در macOS و Linux:

   ```bash
   pip3 install -r requirements.txt
   ```

## اجرای اسکریپت‌های آماده‌سازی داده‌های رونویسی YouTube

### در Windows

```powershell
.\transcripts_prepare.ps1
```

### در macOS و Linux

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->