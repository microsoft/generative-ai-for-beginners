# ٹرانسکرپشن ڈیٹا کی تیاری

ٹرانسکرپشن ڈیٹا کی تیاری کے اسکرپٹس YouTube ویڈیو ٹرانسکرپٹس ڈاؤن لوڈ کرتے ہیں اور انہیں OpenAI ایمبیڈنگز اور فنکشنز کے ساتھ سیمینٹک سرچ کے نمونے میں استعمال کے لیے تیار کرتے ہیں۔

ٹرانسکرپشن ڈیٹا کی تیاری کے اسکرپٹس کو Windows 11، macOS Ventura اور Ubuntu 22.04 کے تازہ ترین ریلیزز پر آزمایا گیا ہے (اور اس کے بعد کے ورژنز).

## مطلوبہ Azure OpenAI Service وسائل بنائیں

> [!IMPORTANT]
> ہم مطابقت یقینی بنانے کے لیے Azure CLI کو تازہ ترین ورژن پر اپ ڈیٹ کرنے کا مشورہ دیتے ہیں
> دیکھیں [دستاویزات](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. ایک ریسورس گروپ بنائیں

> [!NOTE]
> ان ہدایات میں ہم East US میں "semantic-video-search" نامی ریسورس گروپ استعمال کر رہے ہیں۔
> آپ ریسورس گروپ کا نام تبدیل کر سکتے ہیں، لیکن وسائل کا مقام تبدیل کرتے وقت، 
> دستیابی کی [ماڈلز کی جدول دیکھیں](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Azure OpenAI Service کا ایک وسیلہ بنائیں۔

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. اس ایپلیکیشن میں استعمال کے لیے اینڈپوائنٹ اور کیز حاصل کریں

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. درج ذیل ماڈلز ڈیپلائے کریں:
   - `text-embedding-3-small` ورژن `1`، جس کا نام ہے `text-embedding-3-small`
   - `gpt-5-mini` نامی `gpt-5-mini`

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

## مطلوبہ سافٹ ویئر

- [Python 3.12 یا اس کے بعد کا ورژن](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst)؛ نئے ماحول کے لیے Python 3.14.11 تجویز کیا جاتا ہے۔

## ماحولیاتی متغیرات

YouTube ٹرانسکرپشن ڈیٹا کی تیاری کے اسکرپٹس چلانے کے لیے درج ذیل ماحولیاتی متغیرات درکار ہیں۔

### Windows پر

تجویز ہے کہ متغیرات کو اپنے `user` ماحولیاتی متغیرات میں شامل کریں۔
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` کے لیے [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux اور macOS پر

تجویز ہے کہ درج ذیل ایکسپورٹس اپنی `~/.bashrc` یا `~/.zshrc` فائل میں شامل کریں۔

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## مطلوبہ Python لائبریریاں انسٹال کریں

ڈیٹا کی تیاری کے اسکرپٹس اس ریپوزٹری میں شامل ہیں؛ آپ کو الگ نمونہ ریپوزٹری کلون کرنے کی ضرورت نہیں۔ ریپوزٹری کی جڑ سے، scripts فولڈر میں جائیں اور ایک ورچوئل ماحول بنائیں۔

Windows پر:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS اور Linux پر:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube ٹرانسکرپشن ڈیٹا کی تیاری کے اسکرپٹس چلائیں

اپنے آپریٹنگ سسٹم کے لیے کمانڈ `08-building-search-applications/scripts` فولڈر سے چلائیں۔ اسکرپٹس YouTube Data API اور Azure OpenAI کو کال کرتے ہیں، جس پر چارجز لگ سکتے ہیں۔

### Windows پر

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS اور Linux پر

```bash
./prepare_transcripts_ai_show.sh
```

تین منٹ کا سرچ انڈیکس یہاں لکھا جاتا ہے `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->