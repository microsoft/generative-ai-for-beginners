# البناء باستخدام نماذج عائلة Meta 

## مقدمة 

سيتناول هذا الدرس: 

- استكشاف نموذجي Meta الرئيسيين، Llama 3.1 وLlama 3.2، بالإضافة إلى البدائل المتاحة حاليًا والمستخدمة في أمثلة التعليمات البرمجية (Llama 3.3 وLlama 4) 
- فهم حالات الاستخدام والسيناريوهات المناسبة لكل نموذج 
- مثال برمجي يوضح الميزات الفريدة لكل نموذج 


## عائلة نماذج Meta 

سنستكشف في هذا الدرس نموذجين من عائلة Meta، أو «قطيع Llama»: Llama 3.1 وLlama 3.2. تستخدم أمثلة التعليمات البرمجية الحالية عروض Llama 3.3 وLlama 4 المستضافة، لكنها تظل متوقفة خلال فترة التعلم البالغة ستة أشهر الموضحة أدناه.

تأتي هذه النماذج بإصدارات مختلفة، وهي متاحة في [كتالوج نماذج Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **ملاحظة:** أُحيلت GitHub Models إلى التقاعد في نهاية يوليو 2026. إليك مزيدًا من التفاصيل حول استخدام [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) لإنشاء نماذج أولية باستخدام نماذج الذكاء الاصطناعي.

> **عائق دورة الحياة (تم التحقق منه في 11 ديسمبر 2026):** يتوقف العرضان المستضافان `Llama-3.3-70B-Instruct` و `Llama-4-Scout-17B-16E-Instruct` المستخدمان أدناه عن العمل في **3 فبراير 2027**, قبل الموعد النهائي في **11 يونيو 2027** وتظل خيارات التوليد الخاصة بهما دون تغيير، إذ لم يتم التحقق من وجود بديل متوافق من Meta يفي بالأفق الزمني المطلوب. راجع [مراجعة دورة حياة المزوّد](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). ولا يعني ذلك إيقاف أوزان Llama القابلة للتنزيل، ولا أن ناشرًا آخر يُعد بديلًا مكافئًا لهذا الدرس حول Meta.

لإتاحة المختبر المستضاف، يجب على أحد القائمين على الصيانة اختيار مسار استضافة من الناشر نفسه وموثّق دورة حياته: إما نشرًا معتمدًا على حوسبة مُدارة، أو بيئة تشغيل محلية مدعومة بشكل منفصل. تحقّق من ترخيص Llama ومتطلبات المسرّع أو الأجهزة المحلية والتكلفة، وسلوكيات استدعاء الأدوات وإدخال الصور المستخدمة أدناه، قبل تغيير التعليمات البرمجية. لا يوجد بديل مدرج لهذه العروض المستضافة في الجدول الذي جرى التحقق منه؛ فلا تنتقل إلى ناشر آخر ولا تفترض أن تنزيل الأوزان يثبت استمرار عمل المختبر المستضاف.

لم يُرجع كتالوج Foundry Local الذي جرى التحقق منه أي إدخال لـMeta/Llama لهذه
المراجعة. ولا ندّعي توفر بديل عبر Foundry Local أو مختبر محلي فعّال للأدوات/والرؤية.
راجع [مصفوفة التوافق المحلي](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

إصدارات النماذج (كما تناولها هذا الدرس أصلًا): 
- Llama 3.1 - 70B Instruct (متقاعد) 
- Llama 3.1 - 405B Instruct (متقاعد) 
- Llama 3.2 - 11B Vision Instruct (متقاعد) 
- Llama 3.2 - 90B Vision Instruct (متقاعد) 

البدائل المتاحة حاليًا والمستخدمة في أمثلة التعليمات البرمجية: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*ملاحظة: نُبقي على إصدارات Llama 3 المذكورة أعلاه للسياق التاريخي، ولم تعد متاحة في Microsoft Foundry Models.*

## Llama 3.1 

بـ405 مليارات من المعلمات، يندرج Llama 3.1 ضمن فئة نماذج اللغة الكبيرة مفتوحة المصدر. 

يمثل هذا النموذج ترقيةً مقارنة بالإصدار السابق Llama 3، إذ يوفر: 

- نافذة سياق أكبر: 128 ألف رمز مقابل 8 آلاف رمز 
- حدًا أقصى أكبر لرموز الإخراج: 4096 مقابل 2048 
- دعمًا أفضل للغات المتعددة بفضل زيادة عدد رموز التدريب 

تمكّن هذه التحسينات Llama 3.1 من التعامل مع حالات استخدام أكثر تعقيدًا عند إنشاء تطبيقات الذكاء الاصطناعي التوليدي، ومنها: 
- استدعاء الوظائف الأصلي - القدرة على استدعاء الأدوات والوظائف الخارجية خارج سير عمل نموذج اللغة الكبير
- أداء أفضل في التوليد المعزز بالاسترجاع (RAG) بفضل نافذة السياق الأكبر 
- توليد البيانات الاصطناعية - القدرة على إنشاء بيانات فعّالة لمهام مثل الضبط الدقيق 

### استدعاء الوظائف الأصلي 

جرى ضبط Llama 3.1 بدقة ليصبح أكثر فاعلية في استدعاء الوظائف أو الأدوات. كما يتضمن أداتين مدمجتين يستطيع النموذج تحديد حاجته إلى استخدامهما بناءً على مطالبة المستخدم. وهاتان الأداتان هما: 

- **Brave Search** - يمكن استخدامها للحصول على معلومات حديثة، مثل حالة الطقس، عبر البحث على الويب 
- **Wolfram Alpha** - يمكن استخدامها لإجراء حسابات رياضية أكثر تعقيدًا، فلا حاجة إلى كتابة وظائفك الخاصة. 

يمكنك أيضًا إنشاء أدوات مخصصة خاصة بك يستطيع نموذج اللغة الكبير استدعاءها. 

في المثال البرمجي أدناه: 

- نعرّف الأدوات المتاحة (brave_search, wolfram_alpha) في مطالبة النظام. 
- نرسل مطالبة من المستخدم تسأل عن الطقس في مدينة معينة. 
- سيستجيب نموذج اللغة الكبير باستدعاء أداة Brave Search، وسيبدو ذلك على النحو التالي `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*ملاحظة: يقتصر هذا المثال على استدعاء الأداة. للحصول على النتائج، ستحتاج إلى إنشاء حساب مجاني على صفحة Brave API وتعريف الوظيفة نفسها.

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

على الرغم من أن Llama 3.1 نموذج لغة كبير، فإن أحد قيوده هو افتقاره إلى تعدد الوسائط؛ أي عدم قدرته على استخدام أنواع مختلفة من المدخلات، مثل الصور، كمطالبات وتقديم استجابات. وهذه القدرة إحدى الميزات الرئيسية في Llama 3.2. وتشمل ميزاته أيضًا: 

- تعدد الوسائط - القدرة على تقييم المطالبات النصية والصورية معًا 
- إصدارات بأحجام صغيرة إلى متوسطة (11B و90B) - ما يوفر خيارات نشر مرنة، 
- إصدارات نصية فقط (1B و3B) - ما يتيح نشر النموذج على الأجهزة الطرفية، مثل / الأجهزة المحمولة، ويوفر زمن استجابة منخفضًا 

يمثل دعم تعدد الوسائط خطوة كبيرة في عالم النماذج مفتوحة المصدر. يستخدم المثال البرمجي أدناه صورةً ومطالبة نصية لتحليل الصورة. وبما أن Llama 3.2 90B Vision Instruct أُحيل إلى التقاعد، يستخدم المثال `Llama-4-Scout-17B-16E-Instruct`، وهو بديل متاح حاليًا متعدد الوسائط بطبيعته. 


### دعم تعدد الوسائط (مفهوم Llama 3.2؛ يستخدم المثال `Llama-4-Scout-17B-16E-Instruct`)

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

## لا يتوقف التعلم هنا، تابع رحلتك

بعد إكمال هذا الدرس، اطّلع على [مجموعة تعلّم الذكاء الاصطناعي التوليدي](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) لمواصلة تطوير معرفتك بالذكاء الاصطناعي التوليدي!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->