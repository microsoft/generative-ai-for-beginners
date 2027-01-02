# بناء تطبيقات توليد الصور

[![بناء تطبيقات توليد الصور](../../../translated_images/ar/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

هناك أكثر من توليد النصوص في نماذج اللغة الكبيرة. يمكنك أيضًا توليد الصور من الأوصاف النصية. تعد الصور كوسيلة مفيدة عبر مجالات مثل التكنولوجيا الطبية، والهندسة المعمارية، والسياحة، وتطوير الألعاب، والتسويق، وأكثر. في هذا الدرس ننظر إلى نماذج **GPT Image** الحالية ونبني تطبيق توليد الصور.

## مقدمة

يسمح توليد الصور بتحويل موجه بلغة طبيعية إلى صورة. في هذا الدرس نعمل مع عائلة نماذج **`gpt-image`** من OpenAI - الجيل الحالي من نماذج الصور المتاحة على **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** ومنصة OpenAI. هذه النماذج تحل محل نماذج DALL·E القديمة (DALL·E 2/3 نماذج تراثية).

طوال الدرس نستخدم شركة ناشئة تخيلية، **Edu4All**، تبني أدوات تعلم. تريد الفريق توليد رسومات للواجبات ومواد الدراسة.

## أهداف التعلم

بحلول نهاية هذا الدرس ستتمكن من:

- شرح ما هو توليد الصور وأين يكون مفيدًا.
- فهم عائلة نماذج `gpt-image` وكيف تختلف عن نماذج DALL·E التراثية.
- بناء تطبيق توليد الصور بلغة بايثون (وTypeScript / .NET).
- تعديل الصور وتطبيق ضوابط الأمان باستخدام الميتا-موجهات.

## ما هو توليد الصور؟

نماذج توليد الصور تنشئ صورًا من موجه نصي. النماذج الحديثة مثل `gpt-image` مبنية على تقنيات المحولات + الانتشار: يتعلم النموذج العلاقة بين النصوص والصور أثناء التدريب، ثم بناءً على الموجه، يقوم بشكل تكراري "بنزع الضوضاء" من ضجيج عشوائي ليشكل صورة تطابق الوصف.

اثنتان من عائلات نماذج الصور المعروفة هما:

- **`gpt-image` (OpenAI)** - الجيل الحالي، المستخدم في هذا الدرس. يدعم توليد الصور من النص وتحرير الصور (التلوين مع قناع).
- **Midjourney** - نموذج شهير تابع لجهة خارجية مع خدمته الخاصة وسير عمل مستند إلى Discord.

> نماذج الصور القديمة من OpenAI - **DALL·E 2** و **DALL·E 3** - تراثية. DALL·E 3 لم يعد متاحًا للنشر الجديد، وميزات مثل `create_variation` كانت موجودة فقط في DALL·E 2. استخدم نماذج `gpt-image` للتطبيقات الجديدة.

### أي نموذج من `gpt-image` يجب أن أستخدم؟

**مراجعة دورة الحياة، 11 ديسمبر 2026:** تستخدم الأمثلة الآن بلغة Python وTypeScript **`gpt-image-2.5-flare`**, مع تنسيقات طلبات الإنشاء والتحرير الموضحة أدناه. يُعد Flare خيار الصور السريع للاستخدام اليومي؛ ونستخدم الجودة المتوسطة بدلًا من الإعداد الأقصى الأعلى تكلفة. وتزيل هذه الهجرة الاعتماد المباشر على OpenAI `gpt-image-2` إيقاف التشغيل، لكنها **لا تضمن عدم إيقافه نهائيًا حتى 11 يونيو 2027**. لدى Azure وOpenAI المباشر جداول زمنية مختلفة.

| النموذج | ملاحظات |
| --- | --- |
| **`gpt-image-2.5-flare`** | خيار العينة الجديد. يدرج الجدول الزمني العام لـ Azure الإصدار `2026-09-09`، والمتاح عمومًا (GA)، مع تاريخ تقاعد 9 سبتمبر 2027؛ ويورد مرجع Images API الخاص به اللقطة `2026-09-08`. تحقّق من إصدار النشر وSKU المحددين بدلًا من اعتبار هذه التواريخ متطابقة. يستخدم OpenAI المباشر اللقطة `gpt-image-2.5-flare-2026-09-08`، من دون إعلان عن موعد إيقاف في الجدول الذي جرى التحقق منه؛ وهذا لا يشكّل ضمانًا لمدة ستة أشهر. |
| `gpt-image-2` | خيار العينة السابق. إصدار Azure `2026-04-21` يتقاعد في 21 أكتوبر 2027. وقد أوقفه OpenAI المباشر وأغلقه في 10 فبراير 2027. |
| `gpt-image-2.5-sunburst` | خيار آخر متاح عمومًا في Azure وفق الجدول. ليس مطلوبًا لهذا التمرين؛ قيّم تكلفته وجودته قبل التبديل إليه. |
| `gpt-image-1.5` | تقاعد Azure في 16 يونيو 2027 لا يترك سوى خمسة أيام بعد الموعد النهائي، ولا يضمن عدم إيقافه. أوقفه OpenAI المباشر في 1 ديسمبر 2026. |
| `gpt-image-1-mini` | يتقاعد Azure في 7 أبريل 2027؛ وأوقفه OpenAI المباشر في 1 ديسمبر 2026. ليس بديلًا مناسبًا لهذه الفترة. |
| `gpt-image-1` | انتهى عرض Azure التجريبي في 28 أكتوبر 2026. لا تنشره. |

توثّق Azure استخدام Flare على الإصدار v1 [نقطة نهاية التوليد](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) و [نقطة نهاية التحرير](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). وتقبل كلتاهما `1024x1024`, `quality="medium"` و `output_format="png"` وتعيدان بيانات الصور بترميز base64. لا ترسل المعلمة القديمة `response_format` معلمة. إنّ [بطاقة نموذج OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) تؤكد دعم التوليد والتحرير والإكمال داخل الصورة في لقطة OpenAI المباشرة.

قبل التهيئة، أكمل [مراجعة دورة حياة المزوّد](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)، بما في ذلك تواريخ إيقاف الدعم للعملاء الجدد، والتوافر الإقليمي والتكلفة. تمت مراجعة تنسيقات واجهة API بالاستناد إلى الوثائق والاختبارات غير المتصلة، وليس إلى نشر صورة فعلي مباشر.

**لا يزال المختبر المباشر متعذرًا خلال فترة المراجعة هذه.** لم يُرجِع البحث أي إدخال لـ Flare
في الفهرس الإقليمي لمورد الاختبار الذي جرى التحقق منه، ولم يكن أي نموذج صور قد
نُشر. تنص سياسة الصور المباشرة لدى OpenAI على إشعار مسبق بالتقاعد مدته ثلاثة أشهر كحد أدنى
، وليس ستة أشهر. وتحافظ التعليمات أدناه على تمرين التوليد والتحرير لنشرٍ معتمد على نحو منفصل؛ فلا بايتات PNG الوهمية
ولا توليد النصوص باستخدام Foundry Local يتحققان من صلاحية مختبر الصور هذا
.

> **مهم:** نماذج `gpt-image` تعيد الصورة المولدة كـ **base64** (`b64_json`)، وليس كرابط URL. يقوم الكود بفك ترميز سلسلة base64 إلى بايتات ويحفظها - لا يوجد رابط صورة للتحميل.

## الإعداد

يمكنك تشغيل الأمثلة ضد **Azure OpenAI في Microsoft Foundry** (عينات `aoai-*`) أو منصة **OpenAI** (عينات `oai-*`).

### 1. إنشاء ونشر نموذج

بالنسبة إلى Azure، اختر `gpt-image-2.5-flare` عملية نشر بعد التحقق من الإصدار الدقيق والمنطقة ودورة الحياة أعلاه. استخدم [دليل إنشاء مورد](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) إذا لم يكن لديك مورد متوافق بالفعل. وبالنسبة إلى OpenAI المباشر، تأكد من إمكانية الوصول إلى `gpt-image-2.5-flare-2026-09-08`. تترتب رسوم على طلبات الصور؛ ويُجري البرنامج النصي المباشر لـ OpenAI طلبًا واحدًا للتوليد وطلبًا واحدًا للتحرير.

### 2. تكوين ملف `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

اعثر على هذه القيم في صفحة **عمليات النشر** الخاصة بموردك في [بوابة Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). أبقِ عملية نشر الصور منفصلة عن `AZURE_OPENAI_DEPLOYMENT`، الذي تستخدمه الدروس الأخرى للنص. ولا تزال البرامج النصية المستقلة لـ Azure وتطبيق TypeScript يقبلان المتغير القديم كقيمة احتياطية للإعدادات الحالية المخصصة للصور فقط.

للاستخدام المباشر مع OpenAI، عيّن `OPENAI_API_KEY`. يستخدم البرنامج النصي افتراضيًا لقطة Flare المؤرخة؛ عيّن `OPENAI_IMAGE_MODEL` فقط عند اختيار نموذج صور آخر متوافق وخضع لمراجعة دورة حياته عن قصد.

### 3. تثبيت المكتبات

أنشئ ملف `requirements.txt`:

```text
python-dotenv
openai
pillow
```

ثم أنشئ وفعل بيئة افتراضية وقم بالتثبيت:

```bash
python3 -m venv venv
source venv/bin/activate        # ويندوز: venv\Scripts\activate
pip install -r requirements.txt
```

## بناء التطبيق

أنشئ `app.py` بالكود التالي. يولد صورة ويحفظها كـ PNG.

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

شغله بالأمر `python app.py`. ستحصل على صورة PNG محفوظة تحت `images/`.

> كل مكالمة إلى `images.generate` تنتج صورة مختلفة لنفس الموجه - نماذج الصور لا تأخذ معامل `temperature` (هذا تحكم لتوليد النصوص). للحصول على تنويع، استدعِ الـ API مجددًا؛ ولتقليل التنويع، اجعل موجهك أكثر تحديدًا.

## تحرير الصور

`gpt-image` يمكن للنماذج **تعديل** صورة موجودة: قدّم الصورة، مع إمكانية إضافة **قناع** (الذي يحدّد المنطقة المراد تغييرها)، ومطالبة تصف التغيير. وكما في التوليد، تُعاد التعديلات بصيغة base64. يجب أن يكون القناع ملف PNG أصغر من 4 MB، وأن تكون أبعاده مطابقة لأبعاد الصورة المدخلة، وأن تستخدم وحدات البكسل الشفافة للمنطقة المراد تغييرها.

شغّل هذا المثال من دليل الدرس لاستخدام صورة الصالة والقناع المطابق في `images/`. يستخدم العميل نفسه والنشر نفسه المستخدمين في مثال التوليد. استخدم `images.edit`، وليس عملية DALL-E المتوقفة `images.create_variation` عملية.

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
  <img src="../../../translated_images/ar/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ar/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/ar/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## ضبط الحدود باستخدام الميتا-موجهات

بمجرد أن تتمكن من توليد الصور، تحتاج إلى ضوابط أمنية لكي لا ينتج تطبيقك محتوى غير آمن أو خارج العلامة التجارية. **الميتا-موجه** هو نص تسبقه على موجه المستخدم لتقييد مخرجات النموذج.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# مرر `prompt` إلى client.images.generate(...)
```

الآن كل صورة تُولد ضمن الحدود التي يحددها الميتا-موجه. اجمع ذلك مع مرشحات المحتوى المدمجة في Microsoft Foundry لتوفير دفاع متعدد الطبقات.

## المهمة - لنسهل على الطلاب

يحتاج طلاب Edu4All لصور لتقييماتهم. ابنِ تطبيقًا يولد صورًا لـ **الآثار** (اختيار الآثار يعود لك) موضوعًا في سياقات مختلفة ومبتكرة - على سبيل المثال، معلم شهير عند غروب الشمس مع طفل يطالع.

جرب بنفسك، ثم قارن مع الحلول المرجعية:

- **Python (Azure) حل:** قارن عملك مع [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) تطبيق:** استكشف مثال التوليد الكامل في [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) تطبيق:** اطّلع على مثال OpenAI المباشر في [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) تطبيق:** استكشف [مشروع توليد الصور](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) دفتر ملاحظات:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) يحتفظ بمسار SDK الأقدم. ولا يزال عقد طلب Flare وبيئة التشغيل بحاجة إلى التحقق؛ استخدم مثال v1 بلغة Python أو TypeScript لإجراء هذا الترحيل.

للتدريب الموجّه، اعمل على دفاتر الملاحظات الموجودة في [مجلد Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` لـ Azure أو `oai-assignment.ipynb` لـ OpenAI.

## عمل رائع! استمر في التعلم

بعد إكمال هذا الدرس، تحقق من [مجموعة تعلم الذكاء الاصطناعي التوليدي](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) لتستمر في تطوير معرفتك بالذكاء الاصطناعي التوليدي!

توجه إلى الدرس 10 للاستمرار في التعلم.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->