# البناء باستخدام نماذج عائلة ميتا

## مقدمة

ستغطي هذه الدرس:

- استكشاف نموذجي عائلة Meta الرئيسيين - Llama 3.1 وLlama 3.2، بالإضافة إلى البدائل المتاحة حاليًا والمستخدمة في عينات التعليمات البرمجية (Llama 3.3 وLlama 4)
- فهم حالات الاستخدام والسيناريوهات لكل نموذج
- عينة تعليمات برمجية لعرض الميزات الفريدة لكل نموذج 


## عائلة نماذج ميتا

في هذا الدرس، سنستكشف نموذجين من عائلة Meta أو «قطيع Llama» — Llama 3.1 وLlama 3.2. تستخدم أمثلة التعليمات البرمجية القابلة للتشغيل Llama 3.3 وLlama 4، وهما بديلان متاحان حاليًا في كتالوج نماذج Microsoft Foundry.

تتوفر هذه النماذج في نسخ مختلفة وهي متاحة في [كتالوج نماذج Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **ملاحظة:** أُوقفت GitHub Models في نهاية يوليو 2026. إليك مزيدًا من التفاصيل حول استخدام [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) لإنشاء نماذج أولية باستخدام نماذج الذكاء الاصطناعي.

> **ملاحظة:** أُحيلت إصدارات النماذج المحددة التي كُتب هذا الدرس بالاستناد إليها في الأصل (Llama 3.1 70B/405B Instruct، وLlama 3.2 11B/90B Vision Instruct) إلى التقاعد منذ ذلك الحين من كتالوج Microsoft Foundry Models. تستخدم أمثلة التعليمات البرمجية أدناه `Llama-3.3-70B-Instruct` و`Llama-4-Scout-17B-16E-Instruct` كبدائل متاحة حاليًا في كتالوج Microsoft Foundry Models، لذا فهي لا تزال تعمل اليوم.

متغيرات النماذج (كما تم تناولها في هذا الدرس أصلًا): 
- Llama 3.1 - 70B Instruct (متقاعد) 
- Llama 3.1 - 405B Instruct (متقاعد) 
- Llama 3.2 - 11B Vision Instruct (متقاعد) 
- Llama 3.2 - 90B Vision Instruct (متقاعد) 

البدائل المتاحة حاليًا والمستخدمة في أمثلة التعليمات البرمجية: 
- Llama 3.3 - 70B مُدرّب على اتباع التعليمات (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E مُدرّب على اتباع التعليمات (`Llama-4-Scout-17B-16E-Instruct`) 

*ملاحظة: نحتفظ بمتغيرات Llama 3 التي نوقشت أعلاه للسياق التاريخي، ولم تعد متاحة في Microsoft Foundry Models.*

## Llama 3.1

بوجود 405 مليار معلمة، يندرج Llama 3.1 ضمن فئة نماذج اللغة الكبيرة مفتوحة المصدر.

هذا النموذج هو ترقية للإصدار السابق Llama 3 من خلال تقديم:

- نافذة سياق أكبر - 128k رمز مقابل 8k رمز
- أقصى عدد رموز إخراج أكبر - 4096 مقابل 2048
- دعم متعدد اللغات أفضل - بسبب زيادة رموز التدريب

هذه التحديثات تمكن Llama 3.1 من التعامل مع حالات استخدام أكثر تعقيدًا عند بناء تطبيقات الذكاء الاصطناعي التوليدية بما في ذلك:
- استدعاء دوال مدمجة - القدرة على استدعاء أدوات ودوال خارج سير عمل النموذج اللغوي الكبير
- أداء RAG أفضل - بسبب نافذة السياق الأكبر
- توليد بيانات اصطناعية - القدرة على إنشاء بيانات فعالة لمهام مثل التخصيص الدقيق

### استدعاء الدوال المدمجة

تم ضبط Llama 3.1 ليكون أكثر فعالية في إجراء استدعاءات للدوال أو الأدوات. كما يحتوي على أداتين مدمجتين يمكن للنموذج التعرف عليهما كأدوات يجب استخدامها بناءً على مطالبة المستخدم. هذه الأدوات هي:

- **Brave Search** - يمكن استخدامه للحصول على معلومات محدثة مثل حالة الطقس من خلال إجراء بحث على الويب
- **Wolfram Alpha** - يمكن استخدامه لحسابات رياضية أكثر تعقيدًا بحيث لا تحتاج إلى كتابة الدوال الخاصة بك.

يمكنك أيضًا إنشاء أدوات مخصصة خاصة بك يمكن للنموذج اللغوي الكبير استدعاؤها.

في مثال الشيفرة التالي:

- نحدد الأدوات المتاحة (brave_search، wolfram_alpha) في مطالبة النظام.
- نرسل مطالبة مستخدم تسأل عن الطقس في مدينة معينة.
- سيرد النموذج بنداء أداة إلى أداة Brave Search والذي سيظهر هكذا `<|python_tag|>brave_search.call(query="Stockholm weather")`

*ملاحظة: هذا المثال يقوم فقط بنداء الأداة، إذا أردت الحصول على النتائج، ستحتاج إلى إنشاء حساب مجاني على صفحة Brave API وتعريف الدالة نفسها.

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2

على الرغم من كونه نموذجًا لغويًا كبيرًا، فإن أحد قيود Llama 3.1 هو افتقاره للتعددية النمطية، أي عدم القدرة على استخدام أنواع مختلفة من المدخلات مثل الصور كمطالبات وتقديم ردود. هذه القدرة هي واحدة من السمات الأساسية لـ Llama 3.2. وتشمل هذه الميزات أيضًا:

- التعددية النمطية - القدرة على تقييم كل من مطالبات النص والصورة
- نسخ صغيرة إلى متوسطة الحجم (11B و 90B) - توفر خيارات نشر مرنة،
- نسخ النص فقط (1B و 3B) - تتيح نشر النموذج على الأجهزة الطرفية / المحمولة وتوفر زمن استجابة منخفض

يمثّل دعم الوسائط المتعددة خطوة كبيرة في عالم النماذج مفتوحة المصدر. يستخدم مثال التعليمات البرمجية أدناه كلاً من صورة وموجّه نصي للحصول على تحليل للصورة. وبما أن Llama 3.2 90B Vision Instruct قد أُحيل إلى التقاعد، يستخدم المثال `Llama-4-Scout-17B-16E-Instruct`، وهو بديل متاح حاليًا ومتعدد الوسائط بطبيعته. 


### دعم الوسائط المتعددة (مفهوم Llama 3.2؛ يستخدم المثال `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## التعلم لا يتوقف هنا، استمر في الرحلة

بعد إكمال هذا الدرس، تفقد مجموعتنا [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) لمواصلة رفع مستوى معرفتك في الذكاء الاصطناعي التوليدي!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->