# ساخت برنامه‌های تولید تصویر  

[![ساخت برنامه‌های تولید تصویر](../../../translated_images/fa/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)  

مدل‌های زبانی بزرگ بیش از تولید متن هستند. شما همچنین می‌توانید از توصیفات متنی تصویر بسازید. تصاویر به عنوان یک حالت ارتباطی در حوزه‌های پزشکی فناوری، معماری، گردشگری، توسعه بازی، بازاریابی و غیره کاربرد دارند. در این درس به مدل‌های امروز **GPT Image** نگاه می‌کنیم و یک برنامه تولید تصویر می‌سازیم.  

## مقدمه  

تولید تصویر به شما امکان می‌دهد که یک پرس‌وجوی زبان طبیعی را به تصویر تبدیل کنید. در این درس با خانواده مدل‌های **`gpt-image`** از OpenAI کار می‌کنیم - نسل فعلی مدل‌های تصویری موجود در **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** و پلتفرم OpenAI. این مدل‌ها جایگزین مدل‌های قدیمی‌تر DALL·E شده‌اند (DALL·E 2/3 مدل‌های قدیمی هستند).  

در طول درس از یک استارتاپ فرضی به نام **Edu4All** استفاده می‌کنیم که ابزارهای آموزشی می‌سازد. تیم می‌خواهد برای تکالیف و مواد مطالعه تصاویر رنگی تولید کند.  

## اهداف یادگیری  

در پایان این درس قادر خواهید بود:  

- توضیح دهید تولید تصویر چیست و کجا کاربرد دارد.  
- با خانواده مدل `gpt-image` آشنا شوید و تفاوت آن را با مدل‌های قدیمی DALL·E درک کنید.  
- یک برنامه تولید تصویر به زبان پایتون (و تایپ‌اسکریپت/.NET) بسازید.  
- تصاویر را ویرایش و با متاپرومپت‌ها مکانیسم‌های ایمنی را اعمال کنید.  

## تولید تصویر چیست؟  

مدل‌های تولید تصویر، تصویر را از یک توضیح متنی ایجاد می‌کنند. مدل‌های مدرن مثل `gpt-image` مبتنی بر تکنیک‌های ترنسفورمر + دیفیوژن هستند: مدل در طول آموزش رابطه بین متن و تصویر را می‌آموزد، سپس با دریافت یک پرس‌وجو، به صورت تدریجی نویز تصادفی را "برطرف" می‌کند تا تصویری مطابق توضیح بسازد.  

دو خانواده شناخته‌شده مدل‌های تصویری عبارتند از:  

- **`gpt-image` (OpenAI)** - نسل فعلی، استفاده‌شده در این درس. از تولید تصویر از متن و ویرایش تصویر (inpainting با ماسک) پشتیبانی می‌کند.  
- **Midjourney** - یک مدل محبوب شخص ثالث با سرویس اختصاصی و گردش‌کار بر پایه Discord.  

> مدل‌های تصویری قدیمی‌تر OpenAI - **DALL·E 2** و **DALL·E 3** - مدل‌های منسوخ هستند. DALL·E 3 دیگر برای استقرارهای جدید در دسترس نیست و ویژگی‌هایی مثل `create_variation` فقط در DALL·E 2 وجود داشتند. برای برنامه‌های جدید از مدل‌های `gpt-image` استفاده کنید.  

### کدام مدل `gpt-image` را باید استفاده کنم؟  

**بازبینی چرخهٔ عمر، ۱۱ دسامبر ۲۰۲۶:** نمونه‌های Python و TypeScript اکنون از **`gpt-image-2.5-flare`**, با قالب‌های درخواست تولید و ویرایش که در ادامه توضیح داده شده‌اند. Flare گزینهٔ سریع و روزمره برای تصویر است؛ ما به‌جای تنظیم حداکثریِ پرهزینه‌تر، از کیفیت متوسط استفاده می‌کنیم. این مهاجرت، OpenAI مستقیم را `gpt-image-2` خاموش می‌کند، اما این کار **تضمین نمی‌کند که تا ۱۱ ژوئن ۲۰۲۷ منسوخ نشود**. Azure و OpenAI مستقیم برنامه‌های زمانی متفاوتی دارند.

| مدل | یادداشت‌ها |
| --- | --- |
| **`gpt-image-2.5-flare`** | گزینه نمونه جدید. برنامه زمان‌بندی کلی Azure نسخه `2026-09-09`، با دسترسی عمومی (GA)، را با تاریخ بازنشستگی ۹ سپتامبر ۲۰۲۷ فهرست می‌کند؛ مرجع Images API آن اسنپ‌شات `2026-09-08`را فهرست می‌کند. نسخه و SKU دقیقِ استقرار را بررسی کنید و این تاریخ‌ها را قابل‌جایگزینی با یکدیگر فرض نکنید. OpenAI مستقیم از اسنپ‌شات `gpt-image-2.5-flare-2026-09-08`استفاده می‌کند و در برنامه زمان‌بندی بررسی‌شده، هیچ تاریخ خاموشی اعلام نشده است؛ این به معنای تضمین شش‌ماهه نیست. |
| `gpt-image-2` | گزینه نمونه قبلی. نسخه Azure `2026-04-21` در ۲۱ اکتبر ۲۰۲۷ بازنشسته می‌شود. OpenAI مستقیم آن را منسوخ کرده و در ۱۰ فوریه ۲۰۲۷ خاموش می‌کند. |
| `gpt-image-2.5-sunburst` | یک گزینه دیگر Azure با دسترسی عمومی (GA) در برنامه زمان‌بندی. برای این تمرین لازم نیست؛ پیش از تغییر، هزینه و کیفیت آن را ارزیابی کنید. |
| `gpt-image-1.5` | بازنشستگی Azure در ۱۶ ژوئن ۲۰۲۷ فقط پنج روز پس از تاریخ قطع مهلت می‌دهد و تضمینی برای منسوخ‌نشدن نیست. OpenAI مستقیم آن را در ۱ دسامبر ۲۰۲۶ خاموش کرد. |
| `gpt-image-1-mini` | Azure آن را در ۷ آوریل ۲۰۲۷ بازنشسته می‌کند؛ OpenAI مستقیم آن را در ۱ دسامبر ۲۰۲۶ خاموش کرد. برای این بازه جایگزین مناسبی نیست. |
| `gpt-image-1` | پیشنهاد پیش‌نمایش Azure در ۲۸ اکتبر ۲۰۲۶ بازنشسته شد. آن را مستقر نکنید. |

مستندات Azure، Flare را در نقطهٔ پایانی v1 [تولید](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) و [ویرایش](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). هر دو این موارد را می‌پذیرند `1024x1024`, `quality="medium"` و `output_format="png"` و داده‌های تصویر base64 را برمی‌گردانند. پارامتر قدیمیِ `response_format` را ارسال نکنید. این [کارت مدل OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) تولید، ویرایش و نقاشی درون‌تصویر را برای اسنپ‌شات مستقیم OpenAI تأیید می‌کند.

پیش از فراهم‌سازی، بررسیِ [چرخهٔ عمر ارائه‌دهنده](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)را تکمیل کنید، از جمله تاریخ‌های منسوخ‌سازی برای مشتریان جدید، دسترس‌پذیری منطقه‌ای و هزینه. قالب‌های API با مستندات و آزمون‌های آفلاین بررسی شدند، نه با استقرار زندهٔ تصویر.

**آزمایشگاه زنده در این بازهٔ بازبینی همچنان مسدود است.** هیچ ورودی Flare
در فهرست منطقه‌ای منبع آزمایشیِ بررسی‌شده برگردانده نشد و هیچ مدل تصویری
مستقر نشده بود. سیاست تصویری OpenAI مستقیم، حداقل سه ماه مهلت بازنشستگی را
تعیین می‌کند، نه شش ماه. دستورالعمل‌های زیر تمرین تولید و
ویرایش را برای استقراری که جداگانه تأیید شده باشد حفظ می‌کنند؛ نه بایت‌های PNG ساختگی
و نه تولید متن با Foundry Local، این آزمایشگاه تصویر را تأیید نمی‌کنند.

> **مهم:** مدل‌های `gpt-image` تصویر تولیدشده را به صورت **base64** (`b64_json`) بازمی‌گردانند، نه URL. کد شما رشته base64 را رمزگشایی می‌کند به بایت‌ها و ذخیره می‌کند - هیچ URL تصویری برای دانلود وجود ندارد.  

## راه‌اندازی  

شما می‌توانید نمونه‌ها را روی **Azure OpenAI در Microsoft Foundry** (نمونه‌های `aoai-*`) یا پلتفرم **OpenAI** (نمونه‌های `oai-*`) اجرا کنید.  

### ۱. ایجاد و استقرار مدل  

برای Azure، یک `gpt-image-2.5-flare` استقرار را پس از بررسی نسخه، منطقه و چرخهٔ عمر دقیق در بالا انتخاب کنید. از [راهنمای ایجاد منبع](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) استفاده کنید، اگر از قبل منبعی سازگار ندارید. برای OpenAI مستقیم، دسترسی به `gpt-image-2.5-flare-2026-09-08`. درخواست‌های تصویر هزینه دارند؛ اسکریپت مستقیم OpenAI یک درخواست تولید و یک درخواست ویرایش ارسال می‌کند.

### ۲. پیکربندی `.env` خود  

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

این مقادیر را در صفحهٔ **استقرارها** منبع خود در [پورتال Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). استقرار تصویر را از `AZURE_OPENAI_DEPLOYMENT`، که درس‌های دیگر برای متن از آن استفاده می‌کنند. اسکریپت‌های مستقل Azure و برنامهٔ TypeScript همچنان متغیر قدیمی را به‌عنوان جایگزین برای پیکربندی‌های موجودِ فقط-تصویری می‌پذیرند.

برای استفاده مستقیم از OpenAI، تنظیم کنید `OPENAI_API_KEY`. اسکریپت به‌طور پیش‌فرض از snapshot تاریخ‌دار Flare استفاده می‌کند؛ تنظیم کنید `OPENAI_IMAGE_MODEL` فقط زمانی که عمداً مدل تصویری سازگار دیگری را انتخاب می‌کنید که چرخهٔ عمر آن بررسی شده باشد.

### ۳. نصب کتابخانه‌ها  

یک فایل `requirements.txt` ایجاد کنید:  

```text
python-dotenv
openai
pillow
```

سپس محیط مجازی بسازید و فعال کنید و نصب کنید:  

```bash
python3 -m venv venv
source venv/bin/activate        # ویندوز: venv\Scripts\activate
pip install -r requirements.txt
```

## ساخت برنامه  

فایل `app.py` را با کد زیر بسازید. این برنامه یک تصویر تولید و به صورت PNG ذخیره می‌کند.  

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

با اجرای `python app.py` برنامه اجرا می‌شود. یک فایل PNG تحت `images/` ذخیره می‌شود.  

> هر بار که `images.generate` را فراخوانی کنید تصویر متفاوتی برای همان پرس‌وجو تولید می‌شود - مدل‌های تصویری پارامتر `temperature` ندارند (این کنترل تولید متن است). برای تنوع بیشتر، دوباره API را صدا بزنید؛ برای کاهش تنوع، پرس‌وجوی خود را دقیق‌تر کنید.  

## ویرایش تصاویر  

`gpt-image` مدل‌ها می‌توانند **ویرایش کنند** یک تصویر موجود را: تصویر را ارائه کنید، و در صورت تمایل یک **ماسک** (که ناحیه‌ای را که باید تغییر کند مشخص می‌کند)، و یک پرامپت که تغییر را توصیف می‌کند. مانند تولید تصویر، ویرایش‌ها به‌صورت base64 برگردانده می‌شوند. ماسک باید یک فایل PNG با حجم کمتر از ۴ مگابایت باشد، ابعادی برابر با تصویر ورودی داشته باشد و برای ناحیه‌ای که باید تغییر کند از پیکسل‌های شفاف استفاده کند.

این مثال را از پوشهٔ درس اجرا کنید تا از تصویر سالن استراحت و ماسکِ متناظر در `images/`. از همان کلاینت و استقرارِ مثالِ تولید استفاده می‌کند. از `images.edit`، استفاده کنید، نه DALL-E منسوخ‌شده `images.create_variation` عملیات.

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
  <img src="../../../translated_images/fa/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">  
  <img src="../../../translated_images/fa/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">  
  <img src="../../../translated_images/fa/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">  
</div>  

## تعیین محدودیت‌ها با متاپرومپت‌ها  

وقتی توانستید تصویر تولید کنید، نیاز دارید که محدودیت‌هایی قرار دهید تا برنامه شما محتوای ناایمن یا نامناسب تولید نکند. یک **متاپرومپت** متنی است که به ابتدای پرس‌وجوی کاربر اضافه می‌شود تا خروجی مدل محدود شود.  

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# `prompt` را به client.images.generate(...) بدهید
```

حالا هر تصویر در چارچوب محدودیت‌های تعیین‌شده توسط متاپرومپت تولید می‌شود. این را با فیلترهای محتوای داخلی Microsoft Foundry ترکیب کنید تا یک دفاع چندلایه ایجاد کنید.  

## تمرین - فعال‌سازی دانش‌آموزان  

دانش‌آموزان Edu4All برای ارزیابی‌های خود به تصویر نیاز دارند. برنامه‌ای بسازید که تصاویر **بنای تاریخی** (انتخاب بنا بر عهده شماست) را در زمینه‌های مختلف و خلاقانه تولید کند - برای مثال یک نشانه معروف هنگام غروب با کودکی که به آن نگاه می‌کند.  

خودتان امتحان کنید و سپس با راه‌حل‌های مرجع مقایسه کنید:  

- **Python (Azure) راهکار:** کار خود را با [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) برنامه:** نمونه کامل تولید را در [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) برنامه:** نمونه مستقیم OpenAI را در [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) برنامه:** بررسی کنید [پروژه تولید تصویر](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) نوت‌بوک:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) مسیر قدیمی‌تر SDK خود را حفظ کرده است. قرارداد درخواست Flare و زمان اجرای آن هنوز باید اعتبارسنجی شوند؛ برای این مهاجرت از نمونه v1 پایتون یا TypeScript استفاده کنید.

برای تمرین هدایت‌شده، دفترچه‌ها را در [پوشهٔ پایتون](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` برای Azure یا `oai-assignment.ipynb` برای OpenAI.

## کار عالی! به یادگیری ادامه دهید  

پس از اتمام این درس، مجموعه یادگیری [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) را بررسی کنید تا دانش خود در زمینه هوش مصنوعی مولد را ارتقا دهید!  

به درس ۱۰ بروید تا به یادگیری ادامه دهید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->