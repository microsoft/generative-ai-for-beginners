# إعداد بيانات التفريغ النصي

تنزّل نصوص الفيديوهات من YouTube، وتجهّزها للاستخدام مع عينة البحث الدلالي باستخدام تضمينات OpenAI والوظائف.

اختُبرت نصوص إعداد بيانات التفريغ على أحدث إصدارات Windows 11 وmacOS Ventura وUbuntu 22.04 (وما بعدها).

## إنشاء موارد Azure OpenAI Service المطلوبة

> [!IMPORTANT]
> نوصي بتحديث Azure CLI إلى أحدث إصدار لضمان التوافق مع OpenAI
> اطّلع على [الوثائق](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. أنشئ مجموعة موارد

> [!NOTE]
> نستخدم في هذه التعليمات مجموعة الموارد المسماة "semantic-video-search" في شرق الولايات المتحدة.
> يمكنك تغيير اسم مجموعة الموارد، ولكن عند تغيير موقع الموارد، 
> تحقق من [جدول توفر النماذج](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. أنشئ مورداً لـ Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. احصل على نقطة النهاية والمفاتيح لاستخدامها في هذا التطبيق

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. انشر النماذج التالية:
   - `text-embedding-3-small` الإصدار `1`، بالاسم `text-embedding-3-small`
   - `gpt-5-mini` بالاسم `gpt-5-mini`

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

## البرامج المطلوبة

- [Python 3.12 أو إصدار أحدث](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst)؛ ويوصى باستخدام Python 3.14.11 لبيئة جديدة.

## متغيرات البيئة

متغيرات البيئة التالية مطلوبة لتشغيل نصوص إعداد بيانات تفريغ فيديوهات YouTube.

### على Windows

نوصي بإضافة المتغيرات إلى `user` متغيرات البيئة.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` لـ [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### على Linux وmacOS

نوصي بإضافة أوامر التصدير التالية إلى `~/.bashrc` أو `~/.zshrc` ملف.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## تثبيت مكتبات Python المطلوبة

تتضمن هذه المستودعات النصوص البرمجية لإعداد البيانات؛ ولا تحتاج إلى استنساخ مستودع عينات منفصل. من جذر المستودع، انتقل إلى مجلد scripts وأنشئ بيئة افتراضية.

على Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

على macOS وLinux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## تشغيل نصوص إعداد بيانات تفريغ فيديوهات YouTube

شغّل الأمر الخاص بنظام التشغيل لديك من مجلد `08-building-search-applications/scripts` . تستدعي النصوص البرمجية YouTube Data API وAzure OpenAI، وقد تترتب على ذلك رسوم.

### على Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### على macOS وLinux

```bash
./prepare_transcripts_ai_show.sh
```

يُكتب فهرس البحث لمدة ثلاث دقائق إلى `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->