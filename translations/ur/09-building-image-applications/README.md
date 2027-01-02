# تصویری تخلیق کی ایپلیکیشنز بنانا

[![تصویری تخلیق کی ایپلیکیشنز بنانا](../../../translated_images/ur/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLMs صرف متن تخلیق تک محدود نہیں ہیں۔ آپ متن کی وضاحتوں سے تصاویر بھی بنا سکتے ہیں۔ تصاویر ایک قابل استعمال طریقہ ہیں جو MedTech، فنِ تعمیر، سیاحت، گیم ڈویلپمنٹ، مارکیٹنگ اور دیگر شعبوں میں مفید ہیں۔ اس سبق میں ہم آج کے **GPT امیج** ماڈلز کو دیکھتے ہیں اور ایک تصویری تخلیق کی ایپ بناتے ہیں۔

## تعارف

تصویر سازی آپ کو قدرتی زبان کے پرامپٹ کو تصویر میں تبدیل کرنے کی اجازت دیتی ہے۔ اس سبق میں ہم OpenAI کے **`gpt-image`** ماڈلز کے خاندان کے ساتھ کام کرتے ہیں - جو **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** اور OpenAI پلیٹ فارم پر دستیاب تصویر سازی کے موجودہ جنریشن ہیں۔ یہ ماڈلز پرانے DALL·E ماڈلز کی جگہ لیتے ہیں (DALL·E 2/3 پرانے ماڈلز ہیں)۔

پورے سبق میں ہم ایک فرضی اسٹارٹ اپ، **Edu4All**، استعمال کرتے ہیں جو تعلیمی اوزار بناتا ہے۔ ٹیم اسائنمنٹ اور تعلیمی مواد کے لیے تصویری مثالیں تیار کرنا چاہتی ہے۔

## سیکھنے کے مقاصد

اس سبق کے آخر تک آپ یہ کر سکیں گے:

- بیان کریں کہ تصویری تخلیق کیا ہے اور یہ کہاں مفید ہے۔
- `gpt-image` ماڈل خاندان کو سمجھیں اور یہ پرانے DALL·E ماڈلز سے کیسے مختلف ہے۔
- Python (اور TypeScript / .NET) میں ایک تصویری تخلیق کی ایپ بنائیں۔
- تصاویر میں ترمیم کریں اور Safety guardrails کو metaprompts کے ذریعے نافذ کریں۔

## تصویری تخلیق کیا ہے؟

تصویری تخلیق ماڈلز متن کے پرامپٹ سے تصاویر بناتے ہیں۔ جدید ماڈلز جیسے `gpt-image` transformer + diffusion تکنیکوں پر مبنی ہیں: ماڈل تربیت کے دوران متن اور تصویر کے تعلق کو سیکھتا ہے، پھر ایک پرامپٹ دیے جانے پر، بار بار "noise" کو تصویری شکل میں بدلتا ہے جو وضاحت کے مطابق ہو۔

دو مشہور تصویری ماڈلز کے خاندان ہیں:

- **`gpt-image` (OpenAI)** - موجودہ نسل، جسے اس سبق میں استعمال کیا جا رہا ہے۔ یہ متن سے تصویر تخلیق اور تصویر کی ترمیم (ماسک کے ساتھ inpainting) کو سپورٹ کرتا ہے۔
- **Midjourney** - ایک مقبول تیسرے فریق کا ماڈل جس کی اپنی سروس اور Discord پر مبنی ورک فلو ہے۔

> پرانے OpenAI تصویر ماڈلز - **DALL·E 2** اور **DALL·E 3** - اب پرانے ہو چکے ہیں۔ DALL·E 3 نئی تعیناتیوں کے لیے دستیاب نہیں ہے، اور `create_variation` جیسی خصوصیات صرف DALL·E 2 میں تھیں۔ نئی ایپلیکیشنز کے لیے `gpt-image` ماڈلز استعمال کریں۔

### کون سا `gpt-image` ماڈل استعمال کروں؟

**لائف سائیکل کا جائزہ، 11 دسمبر 2026:** Python اور TypeScript کے نمونے اب استعمال کرتے ہیں **`gpt-image-2.5-flare`**, اور ذیل میں بیان کردہ جنریشن اور تدوین کی درخواست کے فارمیٹس کے ساتھ۔ Flare تیز رفتار، روزمرہ استعمال کے لیے تصاویر کا انتخاب ہے؛ ہم زیادہ مہنگی زیادہ سے زیادہ ترتیب کے بجائے درمیانی معیار استعمال کرتے ہیں۔ اس منتقلی سے براہ راست OpenAI `gpt-image-2` کی بندش سے بچا جا سکتا ہے، لیکن یہ **اس بات کی ضمانت نہیں دیتی کہ 11 جون 2027 تک کسی چیز کو فرسودہ قرار نہیں دیا جائے گا**. Azure اور براہ راست OpenAI کے نظام الاوقات مختلف ہیں۔

| ماڈل | نوٹس |
| --- | --- |
| **`gpt-image-2.5-flare`** | نمونے کا نیا انتخاب۔ Azure کے عمومی شیڈول میں ورژن درج ہے `2026-09-09`، GA، ریٹائرمنٹ 9 ستمبر 2027؛ اس کے Images API کے حوالے میں اسنیپ شاٹ درج ہے `2026-09-08`. تعیناتی کے عین ورژن اور SKU کی جانچ کریں، بجائے اس کے کہ ان تاریخوں کو ایک دوسرے کے متبادل سمجھیں۔ براہِ راست OpenAI اسنیپ شاٹ استعمال کرتا ہے `gpt-image-2.5-flare-2026-09-08`، اور جانچے گئے شیڈول میں بندش کا کوئی اعلان نہیں؛ یہ چھ ماہ کی ضمانت نہیں ہے۔ |
| `gpt-image-2` | نمونے کا پچھلا انتخاب۔ Azure ورژن `2026-04-21` 21 اکتوبر 2027 کو ریٹائر ہو جاتا ہے۔ براہِ راست OpenAI نے اسے متروک قرار دے دیا ہے اور 10 فروری 2027 کو بند کر دے گا۔ |
| `gpt-image-2.5-sunburst` | شیڈول میں Azure کا ایک اور GA آپشن۔ اس مشق کے لیے درکار نہیں؛ تبدیل کرنے سے پہلے اس کی لاگت اور معیار کا جائزہ لیں۔ |
| `gpt-image-1.5` | Azure کی ریٹائرمنٹ 16 جون 2027 کو ہے، جو آخری تاریخ کے بعد صرف پانچ دن دیتی ہے، نہ کہ عدمِ تنسیخ کی ضمانت۔ براہِ راست OpenAI نے اسے 1 دسمبر 2026 کو بند کر دیا۔ |
| `gpt-image-1-mini` | Azure اسے 7 اپریل 2027 کو ریٹائر کرتا ہے؛ براہِ راست OpenAI نے اسے 1 دسمبر 2026 کو بند کر دیا۔ اس مدت کے لیے متبادل نہیں۔ |
| `gpt-image-1` | Azure کی پیش نظارہ پیشکش 28 اکتوبر 2026 کو ریٹائر ہو گئی۔ اسے تعینات نہ کریں۔ |

Azure، v1 پر Flare کو دستاویزی شکل دیتا ہے [جنریشن اینڈپوائنٹ](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) اور [ایڈیٹنگ اینڈپوائنٹ](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). دونوں قبول کرتے ہیں `1024x1024`, `quality="medium"` اور `output_format="png"` اور base64 تصویری ڈیٹا واپس کرتے ہیں۔ پرانا `response_format` پیرامیٹر۔ [OpenAI ماڈل کارڈ](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) براہِ راست OpenAI اسنیپ شاٹ کے لیے جنریشن، ایڈیٹنگ اور اِن پینٹنگ کی تصدیق کرتا ہے۔

فراہم کاری سے پہلے، مکمل کریں [فراہم کنندہ کے لائف سائیکل کا جائزہ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)، بشمول نئے صارفین کے لیے فرسودگی کی تاریخیں، علاقائی دستیابی اور لاگت۔ API فارمیٹس کو دستاویزات اور آف لائن ٹیسٹوں کے ساتھ جانچا گیا، نہ کہ لائیو امیج کی تعیناتی میں۔

**اس جائزے کی مدت میں لائیو لیب اب بھی رکی ہوئی ہے.** کوئی Flare اندراج
چیک کیے گئے ٹیسٹ وسائل کے علاقائی کیٹلاگ میں واپس نہیں آیا، اور کوئی تصویری ماڈل
تعینات نہیں کیا گیا۔ Direct OpenAI کی تصویری پالیسی میں ریٹائرمنٹ کا کم از کم نوٹس تین ماہ ہے
چھ ماہ نہیں۔ نیچے دی گئی ہدایات الگ سے منظور شدہ تعیناتی کے لیے تخلیق اور
ترمیم کی مشق برقرار رکھتی ہیں؛ نہ تو فرضی PNG بائٹس
اور نہ ہی Foundry Local کی متنی تخلیق اس تصویری لیب کی توثیق کرتی ہے۔

> **اہم:** `gpt-image` ماڈلز تخلیق شدہ تصویر کو **base64** (`b64_json`) کے طور پر واپس کرتے ہیں، URL کے طور پر نہیں۔ آپ کا کوڈ base64 سٹرنگ کو بائٹس میں ڈی کوڈ کر کے اسے محفوظ کرتا ہے - تصویر ڈاؤن لوڈ کرنے کے لیے کوئی URL نہیں ہوتا۔

## سیٹ اپ

آپ نمونوں کو **Azure OpenAI in Microsoft Foundry** (یعنی `aoai-*` نمونے) یا **OpenAI پلیٹ فارم** (یعنی `oai-*` نمونے) پر چلا سکتے ہیں۔

### 1. ایک ماڈل بنائیں اور تعینات کریں

Azure کے لیے، ایک `gpt-image-2.5-flare` تعیناتی منتخب کریں، اوپر دیے گئے عین ورژن، خطے اور لائف سائیکل کی جانچ کے بعد۔ استعمال کریں [وسیلہ بنانے کی رہنما ہدایات](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) اگر آپ کے پاس پہلے سے کوئی مطابقت رکھنے والا وسیلہ موجود نہیں ہے۔ براہِ راست OpenAI کے لیے، رسائی کی تصدیق کریں `gpt-image-2.5-flare-2026-09-08`۔ تصویری درخواستوں پر معاوضہ عائد ہوتا ہے؛ براہِ راست OpenAI اسکرپٹ ایک جنریشن درخواست اور ایک تدوین کی درخواست بھیجتا ہے۔

### 2. اپنی `.env` ترتیب دیں

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

یہ قدریں اپنے وسیلے کے **Deployments** صفحے پر [Foundry پورٹل](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)میں۔ تصویری تعیناتی کو اس سے الگ رکھیں `AZURE_OPENAI_DEPLOYMENT`، جسے دوسرے اسباق متن کے لیے استعمال کرتے ہیں۔ تنہا Azure اسکرپٹس اور TypeScript ایپ موجودہ صرف تصویری سیٹ اپس کے لیے اب بھی پرانے متغیر کو متبادل کے طور پر قبول کرتی ہیں۔

براہِ راست OpenAI کے لیے، مقرر کریں `OPENAI_API_KEY`. اسکرپٹ بطورِ ڈیفالٹ تاریخ کے ساتھ متعین Flare snapshot استعمال کرتا ہے؛ مقرر کریں `OPENAI_IMAGE_MODEL` صرف اسی وقت جب جان بوجھ کر کسی دوسرے مطابقت رکھنے والے، لائف سائیکل کے لحاظ سے جانچے گئے امیج ماڈل کا انتخاب کیا جا رہا ہو۔

### 3. لائبریریاں انسٹال کریں

`requirements.txt` بنائیں:

```text
python-dotenv
openai
pillow
```

پھر ایک virtual environment بنائیں اور اسے فعال کریں اور انسٹال کریں:

```bash
python3 -m venv venv
source venv/bin/activate        # ونڈوز: venv\Scripts\activate
pip install -r requirements.txt
```

## ایپ بنائیں

`app.py` فائل بنائیں اور درج ذیل کوڈ ڈالیں۔ یہ ایک تصویر تخلیق کرتا ہے اور اسے PNG کی صورت میں محفوظ کرتا ہے۔

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

`python app.py` کے ساتھ اسے چلائیں۔ آپ کو `images/` فولڈر میں PNG محفوظ ملے گا۔

> `images.generate` کی ہر کال ایک ہی پرامپٹ کے لیے مختلف تصویر بناتی ہے - تصویری ماڈلز میں `temperature` پیرامیٹر نہیں ہوتا (یہ متن تخلیق کا کنٹرول ہے)۔ تنوع کے لیے API کو دوبارہ کال کریں؛ تنوع کم کرنے کے لیے اپنے پرامپٹ کو مزید مخصوص بنائیں۔

## تصاویر میں ترمیم کرنا

`gpt-image` ماڈلز کر سکتے ہیں **ترمیم** موجودہ تصویر میں: تصویر فراہم کریں، ایک اختیاری **ماسک** (جو تبدیل کیے جانے والے حصے کی نشاندہی کرتا ہے)، اور تبدیلی کی وضاحت کرنے والا ایک پرامپٹ۔ جنریشن کی طرح، ترمیمات base64 کی صورت میں واپس کی جاتی ہیں۔ ماسک PNG ہونا چاہیے، 4 MB سے چھوٹا ہو، ان پٹ تصویر کے برابر ابعاد رکھتا ہو، اور تبدیل کیے جانے والے حصے کے لیے شفاف پکسلز استعمال کرے۔

لاؤنج کی تصویر اور اس سے مطابقت رکھنے والا ماسک استعمال کرنے کے لیے یہ مثال سبق کی ڈائریکٹری سے چلائیں، `images/`۔ یہ جنریشن کی مثال والا ہی کلائنٹ اور تعیناتی استعمال کرتی ہے۔ استعمال کریں `images.edit`، نہ کہ متروک DALL-E `images.create_variation` آپریشن۔

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/ur/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ur/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ur/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## حدود مقرر کرنا metaprompts کے ساتھ

جب آپ تصاویر تخلیق کر سکتے ہیں، تب آپ کو guardrails کی ضرورت ہوتی ہے تاکہ آپ کی ایپ غیر محفوظ یا برانڈ کے خلاف مواد نہ بنائے۔ ایک **metaprompt** وہ متن ہے جو آپ صارف کے پرامپٹ کے آگے رکھتے ہیں تاکہ ماڈل کی آؤٹ پٹ کو محدود کیا جا سکے۔

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# `prompt` کو client.images.generate(...) میں بھیجیں
```

ہر تصویر اب metaprompt سے مقرر کردہ حدود کے اندر تخلیق کی جاتی ہے۔ اسے Microsoft Foundry میں موجود مواد فلٹرز کے ساتھ یکجا کریں تاکہ مکمل حفاظت ہو۔

## اسائنمنٹ - آئیے طلباء کی مدد کریں

Edu4All کے طلباء کو ان کے اسائنمنٹس کے لیے تصویریں چاہیے۔ ایک ایپ بنائیں جو **monuments** کی تصویریں بنائے (کون سی یادگاروں کی آپ پر منحصر ہے) جو مختلف اور تخلیقی سیاق و سباق میں رکھی جائیں - مثال کے طور پر، ایک مشہور نشان غروب آفتاب کے وقت جسے ایک بچہ دیکھ رہا ہو۔

خود کوشش کریں، پھر حوالہ حل کے ساتھ موازنہ کریں:

- **Python (Azure) حل:** اپنے کام کا موازنہ اس سے کریں [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) ایپ:** مکمل جنریشن کی مثال یہاں دیکھیں [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) ایپ:** براہِ راست OpenAI کی مثال یہاں دیکھیں [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) ایپ:** دیکھیں [تصویر بنانے کا پروجیکٹ](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) نوٹ بک:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) اپنا پرانا SDK راستہ برقرار رکھتی ہے۔ اس کے Flare درخواست کے معاہدے اور رن ٹائم کی ابھی توثیق درکار ہے؛ اس منتقلی کے لیے Python یا TypeScript v1 کی مثال استعمال کریں۔

رہنمائی کے ساتھ مشق کے لیے، نوٹ بکس میں کام کریں [Python فولڈر](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azure کے لیے یا `oai-assignment.ipynb` OpenAI کے لیے۔

## زبردست کام! اپنی تعلیم جاری رکھیں

اس سبق کی تکمیل کے بعد، ہمارے [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) کو دیکھیں تاکہ جنریٹیو AI کی اپنی معلومات میں مزید اضافہ کریں!

سبق 10 کی طرف جائیں تاکہ سیکھنا جاری رکھیں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->