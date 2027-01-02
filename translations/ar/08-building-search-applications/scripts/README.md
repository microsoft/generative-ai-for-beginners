# إعداد بيانات النسخ النصي

تنزّل نصوص إعداد بيانات النسخ النصي مقاطع الفيديو من YouTube وتُعِدّها للاستخدام مع نموذج البحث الدلالي باستخدام تضمينات OpenAI ووظائفها.

اختُبرت نصوص إعداد بيانات النسخ النصي على أحدث إصدارات Windows 11 وmacOS Ventura وUbuntu 22.04 (وما بعدها).

## إنشاء موارد Azure OpenAI Service المطلوبة

> [!IMPORTANT]
> نقترح تحديث Azure CLI إلى أحدث إصدار لضمان التوافق مع OpenAI
> راجع [الوثائق](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. أنشئ مجموعة موارد

> [!NOTE]
> في هذه التعليمات، نستخدم مجموعة الموارد المسماة "semantic-video-search" في شرق الولايات المتحدة.
> يمكنك تغيير اسم مجموعة الموارد، ولكن عند تغيير موقع الموارد، 
> تحقّق من [جدول توفّر النماذج.](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. أنشئ مورد Azure OpenAI Service.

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
   - `text-embedding-3-small` الإصدار `1`، باسم `text-embedding-3-small`
   - `gpt-6-luna` الإصدار `2026-09-22`، باسم `gpt-6-luna`؛ تحقّق أولًا من [مراجعة دورة حياة الموفّر](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) ومدى التوفّر الإقليمي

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

## البرامج المطلوبة

- [Python 3.12 أو إصدار أحدث](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst)؛ يُوصى باستخدام Python 3.14.11 لبيئة جديدة.

## متغيرات البيئة

متغيرات البيئة التالية مطلوبة لتشغيل نصوص إعداد بيانات النسخ النصي من YouTube.

### في Windows

يُوصى بإضافة المتغيرات إلى `user` متغيرات البيئة.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` لـ [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### في Linux وmacOS

يُوصى بإضافة أوامر التصدير التالية إلى `~/.bashrc` أو `~/.zshrc` ملف.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## تثبيت مكتبات Python المطلوبة

تتضمن هذه المستودعات نصوص إعداد البيانات؛ ولا تحتاج إلى استنساخ مستودع نموذج منفصل. من جذر المستودع، انتقل إلى مجلد النصوص البرمجية وأنشئ بيئة افتراضية.

في Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

في macOS وLinux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## تشغيل نصوص إعداد بيانات النسخ النصي من YouTube

شغّل الأمر الخاص بنظام التشغيل لديك من مجلد `08-building-search-applications/scripts` . تستدعي النصوص البرمجية YouTube Data API وAzure OpenAI، وقد تترتب على ذلك رسوم.

### في Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### في macOS وLinux

```bash
./prepare_transcripts_ai_show.sh
```

يُكتب فهرس البحث ذي الثلاث دقائق في `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->